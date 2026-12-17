"""메모리에 커밋 이력을 기록하는 Mini Git.

처음 읽을 때는 파일 아래 main → execute → Repository.commit 순으로 따라간다.
Repository가 상태를 바꾸고, CommitGraph와 InvertedIndex가 조회를 담당한다.
"""

from __future__ import annotations

import shlex
from collections import deque
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path
from random import Random
from time import perf_counter
from typing import Any, TypeVar


# T는 정렬할 원소의 타입이다. LOG에서는 Commit, 성능 비교에서는 숫자가 된다.
T = TypeVar("T")


class CommandError(ValueError):
    """한 줄의 명령이 실패하면 이유를 출력하고 다음 입력을 받는다."""


@dataclass(frozen=True)
class Commit:
    """커밋 하나의 기록. frozen=True로 생성 후 필드 재할당을 막는다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    # 부모 해시를 생성 당시 순서로 보관한다. 루트는 (), 병합은 (현재, 상대)다.
    parents: tuple[str, ...]


class CommitGraph:
    """해시로 커밋을 찾고, 각 부모에서 자식으로도 이동할 수 있게 기록한다."""

    def __init__(self) -> None:
        self.commits: dict[str, Commit] = {}
        self.children: dict[str, list[str]] = {}

    def get(self, commit_hash: str) -> Commit:
        if commit_hash not in self.commits:
            raise CommandError(f"Unknown commit: {commit_hash}")
        return self.commits[commit_hash]

    def add(self, commit: Commit) -> None:
        """모든 검사가 끝난 뒤에만 새 커밋과 연결 정보를 함께 등록한다."""
        if commit.hash in self.commits:
            raise ValueError(f"Duplicate commit: {commit.hash}")
        if len(set(commit.parents)) != len(commit.parents):
            raise ValueError("Duplicate parents")
        # 기존 커밋만 부모로 허용한다. 부모를 따라가면 생성 순서가 계속 앞당겨진다.
        for parent in commit.parents:
            self.get(parent)
        self.commits[commit.hash] = commit
        self.children[commit.hash] = []
        # 예를 들어 B의 부모가 A라면 children[A]에도 B를 넣는다.
        for parent in commit.parents:
            self.children[parent].append(commit.hash)

    def topological_order(self) -> Iterator[Commit]:
        """Kahn 위상 정렬로 모든 부모가 먼저 나온 커밋부터 하나씩 반환한다."""
        # remaining은 아직 출력하지 않은 부모 수(진입차수)다.
        remaining = {}
        ready = deque()
        for commit_hash, commit in self.commits.items():
            remaining[commit_hash] = len(commit.parents)
            if remaining[commit_hash] == 0:
                ready.append(commit_hash)
        # 큐는 먼저 들어온 순서대로 처리한다. yield는 한 건을 건네고 잠시 멈춘다.
        while ready:
            commit_hash = ready.popleft()
            yield self.commits[commit_hash]
            for child in self.children[commit_hash]:
                # 부모가 둘이면 2 → 1 → 0이 되어야 자식 차례가 온다.
                remaining[child] -= 1
                if remaining[child] == 0:
                    ready.append(child)

    def ancestors(self, commit_hash: str) -> list[str]:
        """부모만 따라가는 깊이 우선 탐색(DFS)으로 조상 해시를 한 번씩 모은다."""
        self.get(commit_hash)
        stack = [commit_hash]
        visited = {commit_hash}
        order = []
        while stack:
            current = stack.pop()
            order.append(current)
            # 스택은 마지막에 넣은 것을 먼저 꺼낸다. 첫 부모가 먼저 나오도록 거꾸로 넣는다.
            for parent in reversed(self.commits[current].parents):
                if parent not in visited:
                    visited.add(parent)
                    stack.append(parent)
        # 맨 앞에 있는 시작 커밋은 자기 자신의 조상이 아니다.
        return order[1:]

    def _neighbors(self, commit_hash: str) -> Iterator[str]:
        """PATH에서는 연결을 양쪽으로 걸을 수 있다. 부모 다음에 자식을 하나씩 건넨다."""
        for parent in self.commits[commit_hash].parents:
            yield parent
        for child in self.children[commit_hash]:
            yield child

    def shortest_path(self, start: str, target: str) -> list[str] | None:
        """가장 짧은 경로 중 사전순으로 첫 경로를 반환한다. 연결이 없으면 None이다."""
        self.get(start)
        self.get(target)
        if start == target:
            return [start]

        # 1. 목적지에서 너비 우선 탐색(BFS)을 한다.
        # distance에는 이미 방문한 해시와 목적지까지의 최소 이동 횟수가 함께 남는다.
        distance = {target: 0}
        queue = deque([target])
        while queue:
            current = queue.popleft()
            for neighbor in self._neighbors(current):
                if neighbor not in distance:
                    distance[neighbor] = distance[current] + 1
                    queue.append(neighbor)
        if start not in distance:
            return None

        # 2. 출발점부터 매번 남은 거리를 1 줄인다. 이렇게 해야 최단 경로를 유지한다.
        path = [start]
        current = start
        while current != target:
            next_distance = distance[current] - 1
            candidates = []
            for neighbor in self._neighbors(current):
                if distance[neighbor] == next_distance:
                    candidates.append(neighbor)

            # 같은 거리라면 경로 문자열에서 먼저 달라지는 부분을 비교한다.
            current = min(candidates, key=lambda neighbor: neighbor + "->")
            path.append(current)
        return path


class InvertedIndex:
    """단어나 작성자에서 해당 커밋의 해시 목록을 바로 찾는 역색인."""

    def __init__(self) -> None:
        # 예시: {"login": {"00000002": None}}. 안쪽 사전은 키만 사용한다.
        # 같은 해시를 다시 넣어도 중복되지 않고 처음 추가한 순서가 유지된다.
        self.keywords: dict[str, dict[str, None]] = {}
        self.authors: dict[str, dict[str, None]] = {}

    def add(self, commit: Commit) -> None:
        """메시지의 단어는 소문자로, 작성자 이름은 원문 그대로 기록한다."""
        words = commit.message.lower().split()
        # dict.fromkeys는 중복 단어를 한 번만 남긴다.
        for word in dict.fromkeys(words):
            if word not in self.keywords:
                self.keywords[word] = {}
            self.keywords[word][commit.hash] = None

        if commit.author not in self.authors:
            self.authors[commit.author] = {}
        self.authors[commit.author][commit.hash] = None

    def by_author(self, author: str) -> Iterator[str]:
        return iter(self.authors.get(author, {}))

    def by_keyword(self, query: str, graph: CommitGraph) -> Iterator[str]:
        """검색어의 단어가 같은 순서로 붙어 있는 커밋의 해시를 하나씩 반환한다."""
        phrase = query.lower().split()
        if not phrase:
            return
        # 1. 각 단어가 등장한 커밋 목록을 모은다. 하나라도 없으면 결과가 없다.
        postings = []
        # 반복 단어는 한 번만 조회하되, 원래 검색 문구(phrase)는 그대로 둔다.
        for word in dict.fromkeys(phrase):
            matches = self.keywords.get(word)
            if matches is None:
                return
            postings.append(matches)
        if len(phrase) == 1:
            yield from postings[0]
            return

        # 2. 가장 짧은 목록에서 시작해 모든 단어가 있는 커밋만 남긴다.
        smallest = min(postings, key=len)
        for commit_hash in smallest:
            if not self._has_all_words(commit_hash, postings):
                continue

            # 3. "fix login"을 찾을 때 "fix slow login"은 제외한다.
            message = graph.get(commit_hash).message
            if self._contains_phrase(message.lower().split(), phrase):
                yield commit_hash

    @staticmethod
    def _has_all_words(commit_hash: str, postings: list[dict[str, None]]) -> bool:
        for matches in postings:
            if commit_hash not in matches:
                return False
        return True

    @staticmethod
    def _contains_phrase(words: list[str], phrase: list[str]) -> bool:
        """검색 문구와 같은 길이의 구간을 한 칸씩 옮기며 비교한다."""
        length = len(phrase)
        last_start = len(words) - length
        for start in range(last_start + 1):
            if words[start:start + length] == phrase:
                return True
        return False


def merge_sort(items: Iterable[T], *, key: Callable[[T], Any]) -> list[T]:
    """병합 정렬. 원본은 두고 비교 기준(key)에 따라 정렬한 새 목록을 반환한다."""
    source = list(items)
    destination = source.copy()
    length = len(source)
    # 길이 1인 구간은 이미 정렬되어 있다. 두 구간을 합칠 때마다 폭이 두 배가 된다.
    width = 1
    while width < length:
        for start in range(0, length, 2 * width):
            middle = min(start + width, length)
            end = min(start + 2 * width, length)
            left = start
            right = middle
            for position in range(start, end):
                # 한쪽을 다 썼다면 남은 쪽을 쓴다. 둘 다 남았다면 작은 키를 고른다.
                if left == middle:
                    take_left = False
                elif right == end:
                    take_left = True
                else:
                    # 키가 같을 때 왼쪽을 먼저 택해야 원래 순서가 유지된다.
                    take_left = key(source[left]) <= key(source[right])

                if take_left:
                    destination[position] = source[left]
                    left += 1
                else:
                    destination[position] = source[right]
                    right += 1
        # 방금 채운 목록을 다음 단계의 입력으로 쓴다.
        source, destination = destination, source
        width *= 2
    return source


def insertion_sort(items: Iterable[T], *, key: Callable[[T], Any]) -> list[T]:
    """삽입 정렬. 앞부분의 정렬을 유지하며 원소를 하나씩 끼워 넣는다."""
    result = list(items)
    for index in range(1, len(result)):
        item = result[index]
        item_key = key(item)
        position = index
        # 같은 키는 밀지 않아야 기존 순서가 유지된다.
        while position > 0 and key(result[position - 1]) > item_key:
            result[position] = result[position - 1]
            position -= 1
        result[position] = item
    return result


class Repository:
    """현재 브랜치와 작성자를 관리하고 커밋을 그래프와 색인에 함께 반영한다."""

    def __init__(self) -> None:
        self.graph = CommitGraph()
        self.index = InvertedIndex()
        # branches는 이름 → 마지막 커밋 해시, current_branch는 현재 선택한 이름이다.
        self.branches: dict[str, str | None] = {}
        self.current_branch = "main"
        self.author: str | None = None
        self.next_id = 1

    def init(self, author: str) -> bool:
        """최초 INIT에서만 빈 main을 만든다. 이후 INIT은 작성자만 바꾼다."""
        first_init = self.author is None
        if first_init:
            self.branches["main"] = None
        self.author = author
        return first_init

    @property
    def head(self) -> str | None:
        """현재 브랜치 끝의 커밋 해시. 초기화 직후에는 아직 커밋이 없어 None이다."""
        return self.branches[self.current_branch]

    def _branch_tip(self, name: str) -> str | None:
        if name not in self.branches:
            raise CommandError(f"Unknown branch: {name}")
        return self.branches[name]

    def branch(self, name: str) -> None:
        """현재 끝의 해시만 복사한다. 새 브랜치로 이동하려면 SWITCH를 쓴다."""
        if name in self.branches:
            raise CommandError(f"Branch already exists: {name}")
        self.branches[name] = self.head

    def switch(self, name: str) -> None:
        self._branch_tip(name)
        self.current_branch = name

    def _record(self, message: str, parents: tuple[str, ...]) -> Commit:
        """COMMIT과 MERGE가 공통으로 거치는 저장 단계."""
        assert self.author is not None
        commit = Commit(
            hash=f"{self.next_id:08x}",  # 1 → 00000001, 10 → 0000000a
            message=message,
            author=self.author,
            timestamp=datetime.now(timezone.utc),
            parents=parents,
        )
        # 이력을 저장하고 곧바로 검색 가능하게 만든 뒤 현재 브랜치만 이동한다.
        self.graph.add(commit)
        self.index.add(commit)
        self.branches[self.current_branch] = commit.hash
        self.next_id += 1
        return commit

    def commit(self, message: str) -> Commit:
        head = self.head
        if head is None:
            return self._record(message, ())
        # 원소가 하나인 튜플에는 쉼표가 필요하다.
        return self._record(message, (head,))

    def merge(self, name: str) -> Commit:
        """서로 다른 두 끝을 현재 브랜치, 상대 브랜치 순서로 부모에 기록한다."""
        target = self._branch_tip(name)
        head = self.head
        if head is None or target is None:
            raise CommandError("Cannot merge without two commits")
        if head == target:
            raise CommandError("Cannot merge identical tips")
        return self._record(f"Merge branch '{name}'", (head, target))

    def log(self, order: str | None = None) -> Iterable[Commit]:
        if order is None:
            return self.graph.topological_order()
        # 옵션이 있는 두 경우 모두 병합 정렬을 사용하고 비교 기준만 바꾼다.
        commits = self.graph.commits.values()
        if order == "date":
            return merge_sort(commits, key=lambda commit: commit.timestamp)
        return merge_sort(commits, key=lambda commit: commit.author)


def diff_lines(before: list[str], after: list[str]) -> Iterator[tuple[str, str]]:
    """두 파일에서 순서를 유지하며 공통으로 남길 수 있는 줄을 최대한 많이 찾는다."""
    m, n = len(before), len(after)
    # common[i][j]는 before[i:]와 after[j:]의 최장 공통 부분 수열(LCS) 길이다.
    # 파일 끝에 해당하는 마지막 행과 열은 0으로 둔다. 각 행은 독립적으로 만든다.
    common = []
    for _ in range(m + 1):
        common.append([0] * (n + 1))

    # 오른쪽과 아래쪽 값을 먼저 알아야 하므로 뒤에서부터 채운다.
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if before[i] == after[j]:
                common[i][j] = 1 + common[i + 1][j + 1]
            else:
                common[i][j] = max(common[i + 1][j], common[i][j + 1])

    # 표를 앞에서부터 따라간다. 두 선택의 길이가 같으면 삭제를 먼저 표시한다.
    i = 0
    j = 0
    while i < m and j < n:
        if before[i] == after[j]:
            yield " ", before[i]
            i += 1
            j += 1
        elif common[i + 1][j] >= common[i][j + 1]:
            yield "-", before[i]
            i += 1
        else:
            yield "+", after[j]
            j += 1
    # 한쪽 파일이 먼저 끝나면 남은 줄은 모두 삭제 또는 추가다.
    for line in before[i:]:
        yield "-", line
    for line in after[j:]:
        yield "+", line


def read_lines(filename: str) -> list[str]:
    """UTF-8 파일을 줄 단위로 읽고 맨 앞의 BOM과 각 줄의 줄바꿈을 제거한다."""
    try:
        with Path(filename).open(encoding="utf-8-sig") as file:
            return [line.removesuffix("\n") for line in file]
    except (OSError, UnicodeError) as error:
        raise CommandError(f"Cannot read file: {filename} ({error})") from None


def benchmark(sizes: list[int], repeats: int = 5) -> None:
    """같은 난수 목록으로 두 정렬을 반복 측정하고 실행 시간의 중앙값을 표시한다."""
    random = Random(42)
    print(f"Median of {repeats} runs per sort (ms)")
    print(f"{'Size':>9} {'Merge sort':>14} {'Insertion sort':>16}")
    for size in sizes:
        items = [random.randrange(size) for _ in range(size)]
        merge_times = []
        insertion_times = []
        for _ in range(repeats):
            start = perf_counter()
            merged = merge_sort(items, key=int)
            merge_times.append(perf_counter() - start)

            start = perf_counter()
            inserted = insertion_sort(items, key=int)
            insertion_times.append(perf_counter() - start)
            if merged != inserted:
                raise RuntimeError("Sorting results differ")

        # 기본 5회라면 시간을 오름차순으로 정렬한 뒤 세 번째 값(인덱스 2)을 고른다.
        middle = repeats // 2
        merge_median = insertion_sort(merge_times, key=float)[middle]
        insertion_median = insertion_sort(insertion_times, key=float)[middle]
        print(f"{size:>9} {merge_median * 1000:>14.3f} {insertion_median * 1000:>16.3f}")


# 명령마다 허용하는 인자 개수. 예를 들어 LOG는 옵션이 없거나 하나다.
# BENCHMARK는 크기를 여러 개 받을 수 있어 개수 제한이 없다.
COMMAND_ARITY = {
    "INIT": (1,),
    "BRANCH": (1,),
    "SWITCH": (1,),
    "COMMIT": (1,),
    "LOG": (0, 1),
    "PATH": (2,),
    "ANCESTORS": (1,),
    "SEARCH": (1,),
    "DIFF": (2,),
    "MERGE": (1,),
    "BENCHMARK": None,
    "EXIT": (0,),
    "QUIT": (0,),
}
STANDALONE_COMMANDS = {"INIT", "DIFF", "BENCHMARK", "EXIT", "QUIT"}


def split_command(line: str) -> list[str]:
    """따옴표 안의 공백과 Windows 경로의 역슬래시를 보존하며 입력을 나눈다."""
    lexer = shlex.shlex(line, posix=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    lexer.escape = ""
    try:
        return list(lexer)
    except ValueError:
        raise CommandError("Invalid args") from None


def print_commits(commits: Iterable[Commit], empty: str = "No commits") -> None:
    """로그와 검색 결과를 한 건씩 출력한다. 비었을 때의 문구는 호출자가 정한다."""
    has_commits = False
    for commit in commits:
        has_commits = True
        timestamp = commit.timestamp.isoformat(sep=" ")
        print(f"commit {commit.hash} ({commit.author}, {timestamp})")
        print(commit.message)
    if not has_commits:
        print(empty)


def report_commit(repo: Repository, commit: Commit) -> None:
    print(f"[{repo.current_branch} {commit.hash}] {commit.message}")


def execute(repo: Repository, line: str) -> bool:
    """한 줄을 해석하고 실행한다. 종료 명령을 받았을 때만 False를 돌려준다."""
    tokens = split_command(line)
    if not tokens:
        return True
    # 명령어만 대문자로 바꾼다. 작성자와 메시지의 대소문자는 그대로 둔다.
    command = tokens[0].upper()
    args = tokens[1:]
    if command not in COMMAND_ARITY:
        raise CommandError(f"Unknown command: {command}")
    arity = COMMAND_ARITY[command]
    if arity is not None and len(args) not in arity:
        raise CommandError("Invalid args")
    for arg in args:
        if not arg.strip():
            raise CommandError("Invalid args")
    if command not in STANDALONE_COMMANDS and repo.author is None:
        raise CommandError("Repository not initialized")

    match command:
        case "EXIT" | "QUIT":
            return False

        case "INIT":
            first_init = repo.init(args[0])
            if first_init:
                print("Initialized repository.")
            else:
                print("Updated current user.")
            print(f"Current branch: {repo.current_branch}")
            print(f"Current user: {repo.author}")

        case "BRANCH":
            repo.branch(args[0])
            print(f"Created branch: {args[0]}")

        case "SWITCH":
            repo.switch(args[0])
            print(f"Switched to branch: {args[0]}")

        case "COMMIT":
            commit = repo.commit(args[0])
            report_commit(repo, commit)

        case "LOG":
            if not args:
                print_commits(repo.log())
            elif args[0] == "--sort-by=date":
                print_commits(repo.log("date"))
            elif args[0] == "--sort-by=author":
                print_commits(repo.log("author"))
            else:
                raise CommandError("Invalid args")

        case "PATH":
            start, target = args
            path = repo.graph.shortest_path(start, target)
            if path is None:
                print("No path")
            else:
                print("Path: " + " -> ".join(path))

        case "ANCESTORS":
            ancestors = repo.graph.ancestors(args[0])
            if ancestors:
                print("Ancestors: " + ", ".join(ancestors))
            else:
                print("No ancestors")

        case "SEARCH":
            query = args[0]
            # 원문을 봐야 --author=Kim 옵션과 "--author=Kim" 문구를 구별할 수 있다.
            raw_query = line.lstrip().split(maxsplit=1)[1]
            if raw_query.startswith("--author="):
                author = query.removeprefix("--author=")
                if not author.strip():
                    raise CommandError("Invalid args")
                hashes = repo.index.by_author(author)
            elif query.startswith("--") and raw_query.startswith("--"):
                raise CommandError("Invalid args")
            else:
                hashes = repo.index.by_keyword(query, repo.graph)
            # 색인에서 받은 해시를 출력할 때마다 실제 커밋으로 바꾼다.
            matches = (repo.graph.get(commit_hash) for commit_hash in hashes)
            print_commits(matches, "No matches")

        case "MERGE":
            commit = repo.merge(args[0])
            report_commit(repo, commit)

        case "DIFF":
            before = read_lines(args[0])
            after = read_lines(args[1])
            for prefix, line_text in diff_lines(before, after):
                print(f"{prefix} {line_text}")

        case "BENCHMARK":
            sizes = []
            for arg in args:
                try:
                    size = int(arg)
                except ValueError:
                    raise CommandError("Invalid args") from None
                if size <= 0:
                    raise CommandError("Invalid args")
                sizes.append(size)
            if not sizes:
                sizes = [250, 1000, 2500]
            benchmark(sizes)
    return True


def main() -> None:
    """저장소 하나를 만들고 종료할 때까지 같은 저장소에 명령을 전달한다."""
    repo = Repository()
    while True:
        try:
            line = input("mini-git> ")
            keep_running = execute(repo, line)
            if not keep_running:
                return
        except CommandError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print()
            return


if __name__ == "__main__":
    main()

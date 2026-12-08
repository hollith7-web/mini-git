"""A session-local Mini Git CLI for exploring commit graphs and indexes."""

from __future__ import annotations

import shlex
from collections import deque
from collections.abc import Callable, Iterable, Iterator
from dataclasses import dataclass
from datetime import datetime, timezone
from itertools import chain
from pathlib import Path
from random import Random
from time import perf_counter
from typing import Any, TypeVar


T = TypeVar("T")


class CommandError(ValueError):
    """An input or repository error that the REPL can report and recover from."""


@dataclass(frozen=True)
class Commit:
    """An immutable metadata record with zero or more parent IDs."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    parents: tuple[str, ...]


class CommitGraph:
    """Store commits by hash and maintain reverse (parent-to-child) links."""

    def __init__(self) -> None:
        self.commits: dict[str, Commit] = {}
        self.children: dict[str, list[str]] = {}

    def get(self, commit_hash: str) -> Commit:
        try:
            return self.commits[commit_hash]
        except KeyError:
            raise CommandError(f"Unknown commit: {commit_hash}") from None

    def add(self, commit: Commit) -> None:
        """Append a new node whose distinct parents already exist."""
        if commit.hash in self.commits:
            raise ValueError(f"Duplicate commit: {commit.hash}")
        if len(set(commit.parents)) != len(commit.parents):
            raise ValueError("Duplicate parents")
        for parent in commit.parents:
            self.get(parent)
        self.commits[commit.hash] = commit
        self.children[commit.hash] = []
        for parent in commit.parents:
            self.children[parent].append(commit.hash)

    def topological_order(self) -> Iterator[Commit]:
        """Yield Commit records parent-first from this graph, with FIFO ties."""
        remaining = {
            commit_hash: len(commit.parents)
            for commit_hash, commit in self.commits.items()
        }
        ready = deque(commit_hash for commit_hash, count in remaining.items() if count == 0)
        while ready:
            commit_hash = ready.popleft()
            yield self.commits[commit_hash]
            for child in self.children[commit_hash]:
                remaining[child] -= 1
                if remaining[child] == 0:
                    ready.append(child)

    def ancestors(self, commit_hash: str) -> list[str]:
        """Return DFS-ordered ancestor hashes for commit_hash, or [] for a root."""
        self.get(commit_hash)
        stack = [commit_hash]
        visited = {commit_hash}
        order = []
        while stack:
            current = stack.pop()
            order.append(current)
            for parent in reversed(self.commits[current].parents):
                if parent not in visited:
                    visited.add(parent)
                    stack.append(parent)
        return order[1:]

    def _neighbors(self, commit_hash: str) -> Iterator[str]:
        return chain(self.commits[commit_hash].parents, self.children[commit_hash])

    def shortest_path(self, start: str, target: str) -> list[str] | None:
        """Return the least lexical shortest path from start to target, or None if disconnected."""
        self.get(start)
        self.get(target)
        if start == target:
            return [start]

        # Distances measured from the destination tell us which next steps
        # can still complete a shortest path from the current node.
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

        path = [start]
        current = start
        while current != target:
            next_distance = distance[current] - 1
            current = min(
                (neighbor for neighbor in self._neighbors(current)
                 if distance[neighbor] == next_distance),
                key=lambda neighbor: neighbor + "->",
            )
            path.append(current)
        return path


class InvertedIndex:
    """Map words and authors to insertion-ordered sets of commit hashes."""

    def __init__(self) -> None:
        self.keywords: dict[str, dict[str, None]] = {}
        self.authors: dict[str, dict[str, None]] = {}

    def add(self, commit: Commit) -> None:
        for word in dict.fromkeys(commit.message.lower().split()):
            self.keywords.setdefault(word, {})[commit.hash] = None
        self.authors.setdefault(commit.author, {})[commit.hash] = None

    def by_author(self, author: str) -> Iterator[str]:
        return iter(self.authors.get(author, {}))

    def by_keyword(self, query: str, graph: CommitGraph) -> Iterator[str]:
        """Yield hashes matching query in graph, e.g. 'login feature' as consecutive tokens."""
        phrase = query.lower().split()
        if not phrase:
            return
        postings = []
        for word in dict.fromkeys(phrase):
            matches = self.keywords.get(word)
            if matches is None:
                return
            postings.append(matches)
        if len(phrase) == 1:
            yield from postings[0]
            return

        smallest = min(postings, key=len)
        phrase_length = len(phrase)
        for commit_hash in smallest:
            if not all(commit_hash in matches for matches in postings):
                continue
            words = graph.get(commit_hash).message.lower().split()
            if any(words[i:i + phrase_length] == phrase
                   for i in range(len(words) - phrase_length + 1)):
                yield commit_hash


def merge_sort(items: Iterable[T], *, key: Callable[[T], Any]) -> list[T]:
    """Return items stably ordered by key, e.g. merge_sort([3, 1], key=int) gives [1, 3]."""
    source = list(items)
    destination = source.copy()
    length = len(source)
    width = 1
    while width < length:
        for start in range(0, length, 2 * width):
            middle = min(start + width, length)
            end = min(start + 2 * width, length)
            left, right = start, middle
            for position in range(start, end):
                if left < middle and (right == end or key(source[left]) <= key(source[right])):
                    destination[position] = source[left]
                    left += 1
                else:
                    destination[position] = source[right]
                    right += 1
        source, destination = destination, source
        width *= 2
    return source


def insertion_sort(items: Iterable[T], *, key: Callable[[T], Any]) -> list[T]:
    """Return a stably sorted copy by shifting larger items to the right."""
    result = list(items)
    for index in range(1, len(result)):
        item = result[index]
        item_key = key(item)
        position = index
        while position > 0 and key(result[position - 1]) > item_key:
            result[position] = result[position - 1]
            position -= 1
        result[position] = item
    return result


class Repository:
    """Manage the active branch, author, commit graph, and search indexes."""

    def __init__(self) -> None:
        self.graph = CommitGraph()
        self.index = InvertedIndex()
        self.branches: dict[str, str | None] = {}
        self.current_branch = "main"
        self.author: str | None = None
        self.next_id = 1

    def init(self, author: str) -> bool:
        """Create main on first use and set the author for future commits."""
        first_init = self.author is None
        if first_init:
            self.branches["main"] = None
        self.author = author
        return first_init

    @property
    def head(self) -> str | None:
        return self.branches[self.current_branch]

    def _branch_tip(self, name: str) -> str | None:
        if name not in self.branches:
            raise CommandError(f"Unknown branch: {name}")
        return self.branches[name]

    def branch(self, name: str) -> None:
        if name in self.branches:
            raise CommandError(f"Branch already exists: {name}")
        self.branches[name] = self.head

    def switch(self, name: str) -> None:
        self._branch_tip(name)
        self.current_branch = name

    def _record(self, message: str, parents: tuple[str, ...]) -> Commit:
        assert self.author is not None
        commit = Commit(
            f"{self.next_id:08x}", message, self.author, datetime.now(timezone.utc), parents
        )
        self.graph.add(commit)
        self.index.add(commit)
        self.branches[self.current_branch] = commit.hash
        self.next_id += 1
        return commit

    def commit(self, message: str) -> Commit:
        head = self.head
        return self._record(message, (head,) if head is not None else ())

    def merge(self, name: str) -> Commit:
        """Record a merge of two distinct tips in current-then-target order."""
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
        if order == "date":
            return merge_sort(self.graph.commits.values(), key=lambda commit: commit.timestamp)
        return merge_sort(self.graph.commits.values(), key=lambda commit: commit.author)


def diff_lines(before: list[str], after: list[str]) -> Iterator[tuple[str, str]]:
    """Find a longest common subsequence of lines and emit an edit script."""
    m, n = len(before), len(after)
    common = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if before[i] == after[j]:
                common[i][j] = 1 + common[i + 1][j + 1]
            else:
                common[i][j] = max(common[i + 1][j], common[i][j + 1])

    i = j = 0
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
    yield from (("-", line) for line in before[i:])
    yield from (("+", line) for line in after[j:])


def read_lines(filename: str) -> list[str]:
    """Read UTF-8 text with optional BOM and normalize line endings."""
    try:
        with Path(filename).open(encoding="utf-8-sig") as file:
            return [line.removesuffix("\n") for line in file]
    except (OSError, UnicodeError) as error:
        raise CommandError(f"Cannot read file: {filename} ({error})") from None


def benchmark(sizes: list[int], repeats: int = 5) -> None:
    """Time both sorts on identical seeded input and report median durations."""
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

        merge_median = insertion_sort(merge_times, key=float)[repeats // 2]
        insertion_median = insertion_sort(insertion_times, key=float)[repeats // 2]
        print(f"{size:>9} {merge_median * 1000:>14.3f} {insertion_median * 1000:>16.3f}")


COMMAND_ARITY = {
    "INIT": (1,), "BRANCH": (1,), "SWITCH": (1,), "COMMIT": (1,), "LOG": (0, 1),
    "PATH": (2,), "ANCESTORS": (1,), "SEARCH": (1,), "DIFF": (2,), "MERGE": (1,),
    "BENCHMARK": None, "EXIT": (0,), "QUIT": (0,),
}
STANDALONE_COMMANDS = {"INIT", "DIFF", "BENCHMARK", "EXIT", "QUIT"}


def split_command(line: str) -> list[str]:
    """Accept single or double quotes and preserve literal Windows backslashes."""
    lexer = shlex.shlex(line, posix=True)
    lexer.whitespace_split = True
    lexer.commenters = ""
    lexer.escape = ""
    try:
        return list(lexer)
    except ValueError:
        raise CommandError("Invalid args") from None


def print_commits(commits: Iterable[Commit], empty: str = "No commits") -> None:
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
    """Run one command. Return False when the user asks to leave the REPL."""
    tokens = split_command(line)
    if not tokens:
        return True
    command, *args = tokens
    command = command.upper()
    if command not in COMMAND_ARITY:
        raise CommandError(f"Unknown command: {command}")
    arity = COMMAND_ARITY[command]
    if (arity is not None and len(args) not in arity) or any(not arg.strip() for arg in args):
        raise CommandError("Invalid args")
    if command not in STANDALONE_COMMANDS and repo.author is None:
        raise CommandError("Repository not initialized")

    match command:
        case "EXIT" | "QUIT":
            return False
        case "INIT":
            first_init = repo.init(args[0])
            print("Initialized repository." if first_init else "Updated current user.")
            print(f"Current branch: {repo.current_branch}")
            print(f"Current user: {repo.author}")
        case "BRANCH":
            repo.branch(args[0])
            print(f"Created branch: {args[0]}")
        case "SWITCH":
            repo.switch(args[0])
            print(f"Switched to branch: {args[0]}")
        case "COMMIT":
            report_commit(repo, repo.commit(args[0]))
        case "LOG":
            if not args:
                print_commits(repo.log())
            else:
                if args[0] not in {"--sort-by=date", "--sort-by=author"}:
                    raise CommandError("Invalid args")
                print_commits(repo.log(args[0].partition("=")[2]))
        case "PATH":
            path = repo.graph.shortest_path(*args)
            print("Path: " + " -> ".join(path) if path is not None else "No path")
        case "ANCESTORS":
            ancestors = repo.graph.ancestors(args[0])
            print("Ancestors: " + ", ".join(ancestors) if ancestors else "No ancestors")
        case "SEARCH":
            query = args[0]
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
            print_commits((repo.graph.get(commit_hash) for commit_hash in hashes), "No matches")
        case "MERGE":
            report_commit(repo, repo.merge(args[0]))
        case "DIFF":
            for prefix, line_text in diff_lines(read_lines(args[0]), read_lines(args[1])):
                print(f"{prefix} {line_text}")
        case "BENCHMARK":
            try:
                sizes = [int(arg) for arg in args] if args else [250, 1000, 2500]
            except ValueError:
                raise CommandError("Invalid args") from None
            if any(size <= 0 for size in sizes):
                raise CommandError("Invalid args")
            benchmark(sizes)
    return True


def main() -> None:
    """Prompt, dispatch, and recover from input errors until exit or EOF."""
    repo = Repository()
    while True:
        try:
            if not execute(repo, input("mini-git> ")):
                return
        except CommandError as error:
            print(error)
        except (EOFError, KeyboardInterrupt):
            print()
            return


if __name__ == "__main__":
    main()

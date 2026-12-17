"""한 줄의 입력을 해석하고 해당 기능을 호출한 뒤 결과를 출력한다."""

from __future__ import annotations

import shlex
from collections.abc import Iterable

from .benchmark import benchmark
from .diff import diff_lines, read_lines
from .models import CommandError, Commit
from .repository import Repository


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

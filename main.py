"""Mini Git 실행 시작점. main → execute → Repository 순서로 읽는다."""

from __future__ import annotations

from mini_git.cli import execute
from mini_git.models import CommandError
from mini_git.repository import Repository

# 기존 실습 예제와 테스트의 from main import ... 사용 방식을 유지한다.
from mini_git.benchmark import benchmark
from mini_git.cli import COMMAND_ARITY, STANDALONE_COMMANDS, print_commits, report_commit, split_command
from mini_git.diff import diff_lines, read_lines
from mini_git.graph import CommitGraph
from mini_git.index import InvertedIndex
from mini_git.models import Commit
from mini_git.sorting import insertion_sort, merge_sort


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

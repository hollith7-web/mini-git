"""Run the peer-review examples through the real Mini Git CLI."""

import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


ENTRY = Path(__file__).resolve().with_name("main.py")
ROOT = ['init "Alice Kim"', "branch island", 'commit "Initial commit"']
FORK = ROOT + [
    "branch feature",
    "switch feature",
    'init "Bora Park"',
    'commit "Add login feature"',
    "switch main",
    'init "Ada Lee"',
    'commit "Add payment feature"',
]
MERGED = FORK + ["merge feature"]
ISLAND = ["switch island", 'commit "Independent root"']

# Each case starts a fresh repository so its hashes also work in isolation.
CASES = {
    "1-1": ("초기화와 첫 커밋", [
        "log", 'iNiT "Alice Kim"', "log", 'commit "Initial commit"', "log",
    ]),
    "1-2": ("브랜치 전환과 분기", FORK + [
        "ancestors 00000002", "ancestors 00000003", "path 00000002 00000003",
    ]),
    "1-3": ("연속 병합과 부모 우선 로그", MERGED + [
        "switch feature", 'commit "Update login"', "switch main", "merge feature",
        "log", "ancestors 00000006",
    ]),
    "1-4": ("최단 경로, 동률, 연결 단절", MERGED + [
        "path 00000001 00000004", "path 00000002 00000003", "path 00000004 00000001",
    ] + ISLAND + [
        "path 00000001 00000005", "path 00000005 00000005", "path 00000001 deadbeef",
    ]),
    "1-5": ("병합 조상과 공통 루트", MERGED + [
        "ancestors 00000004", "ancestors 00000001",
    ]),
    "1-6": ("키워드와 작성자 검색, 두 가지 정렬", MERGED + [
        "search login", 'search "LOGIN FEATURE"', 'search "feature login"',
        'search --author="Ada Lee"', "log --sort-by=date", "log --sort-by=author",
    ]),
    "diff": ("보너스 · 두 파일의 줄 비교", ['diff "before file.txt" "after file.txt"']),
    "merge": ("보너스 · 두 부모와 브랜치 포인터", MERGED + [
        "ancestors 00000004", "switch feature", 'commit "Continue feature"',
        "ancestors 00000005",
    ]),
    "benchmark": ("보너스 · 정렬 시간 비교", ["benchmark 250 1000 2500"]),
}


def run_case(case: str, directory: Path) -> None:
    """Pair redirected prompts with their input lines for a readable transcript."""
    title, commands = CASES[case]
    print(f"\n=== {case}  {title} ===", flush=True)
    if case == "diff":
        for name, content in (("before file.txt", "keep\nold\n"), ("after file.txt", "keep\nnew\n")):
            (directory / name).write_text(content, encoding="utf-8")
            print(f"[{name}]\n{content}")

    lines = commands + ["quit"]
    process = subprocess.run(
        [sys.executable, "-X", "utf8", str(ENTRY)],
        cwd=directory,
        input="\n".join(lines) + "\n",
        stdout=subprocess.PIPE,
        encoding="utf-8",
        check=True,
    )
    prompt = "mini-git> "
    replies = process.stdout.split(prompt)
    if replies[0] or len(replies) != len(lines) + 1:
        raise RuntimeError(f"CLI 출력 형식을 확인하세요.\n{process.stdout}")
    for command, reply in zip(lines, replies[1:]):
        print(prompt + command)
        print(reply, end="")


def main() -> None:
    # Windows may default to a legacy code page when PowerShell captures output.
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Mini Git 동료평가 시연")
    parser.add_argument("case", nargs="?", default="all", choices=["all", *CASES])
    parser.add_argument("--step", action="store_true", help="각 시연 후 Enter로 진행")
    args = parser.parse_args()
    cases = list(CASES) if args.case == "all" else [args.case]
    with TemporaryDirectory(prefix="mini-git-demo-") as directory:
        for index, case in enumerate(cases):
            run_case(case, Path(directory))
            if args.step and index + 1 < len(cases):
                if input("\nEnter로 다음 문항 진행, q로 종료 > ").strip().lower() == "q":
                    break


if __name__ == "__main__":
    main()

"""실제 main.py에 예제 명령을 보내고 입력과 출력을 한 줄씩 짝지어 보여 준다."""

import argparse
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory


ENTRY = Path(__file__).resolve().with_name("main.py")
# 공통 이력을 순서대로 만든다. island는 첫 커밋 전에 갈라져 독립된 루트가 된다.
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

# 문항마다 새 저장소에서 시작한다. 한 문항만 실행해도 해시는 1부터 시작한다.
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


def run_case(case: str, directory: Path, raw: bool = False) -> None:
    """명령 목록을 별도 프로세스에 보내고 실제 출력에 입력한 명령을 덧붙인다."""
    title, commands = CASES[case]
    prefix = {"diff": "5-1 ", "merge": "5-2 ", "benchmark": "5-3 "}.get(case, "")
    label = case if raw else prefix + case
    print(f"\n=== {label}  {title} ===", flush=True)
    if case == "diff":
        for name, content in (("before file.txt", "keep\nold\n"), ("after file.txt", "keep\nnew\n")):
            (directory / name).write_text(content, encoding="utf-8")
            print(f"[{name}]\n{content}")

    lines = commands + ["quit"]
    # 한글과 공백이 포함된 입력도 같은 방식으로 읽도록 자식 프로세스에 UTF-8을 지정한다.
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
    pairs = list(zip(lines, replies[1:], strict=True))
    if not raw:
        from review.display import show_cli
        show_cli(case, pairs)
        return
    for command, reply in pairs:
        print(prompt + command)
        print(reply, end="")


def main() -> None:
    # PowerShell에서 결과를 파일로 받을 때도 한글이 깨지지 않도록 한다.
    if not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    from review.display import QUESTIONS, show_question

    parser = argparse.ArgumentParser(description="Mini Git 동료평가 시연")
    bonuses = {"5-1": "diff", "5-2": "merge", "5-3": "benchmark"}
    parser.add_argument("case", nargs="?", default="all",
                        choices=["all", "review", *CASES, *QUESTIONS, *bonuses])
    parser.add_argument("--step", action="store_true", help="각 시연 후 Enter로 진행")
    parser.add_argument("--raw", action="store_true", help="기능 및 보너스의 전체 CLI 기록")
    args = parser.parse_args()
    if args.raw and (args.case in QUESTIONS or args.case == "review"):
        parser.error("--raw는 CLI와 보너스 9개 시연에만 사용할 수 있습니다.")
    if args.case == "review":
        cases = [case for case in CASES if case.startswith("1-")] + list(QUESTIONS) + list(bonuses)
    elif args.case == "all":
        cases = list(CASES)
    else:
        cases = [args.case]
    with TemporaryDirectory(prefix="mini-git-demo-") as directory:
        for index, case in enumerate(cases):
            if case in QUESTIONS:
                show_question(case)
            else:
                run_case(bonuses.get(case, case), Path(directory), args.raw)
            if args.step and index + 1 < len(cases):
                if input("\nEnter로 다음 문항 진행, q로 종료 > ").strip().lower() == "q":
                    break


if __name__ == "__main__":
    main()

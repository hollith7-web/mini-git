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
        "log", 'init "Alice Kim"', "log", 'commit "Initial commit"', "log",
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


# CLI가 노출하는 동작만 시연한다. 내부 검사와 가정 변경 실험은 --explain에서 실행한다.
REVIEW_CASES = {
    "2-1": ("브랜치 전환과 작성자 변경", MERGED + [
        "switch feature", 'commit "Continue feature"', "init Kim", "log",
    ]),
    "2-2": ("같은 메시지로 두 번 커밋해도 ID가 다른가?", [
        "init Ada", "commit same", "commit same", "log",
    ]),
    "2-3": ("저장 전후의 단어 검색과 문구 검색", [
        'init "Ada Lee"', "search login", 'commit "Login login feature"',
        "search login", 'commit "feature login added"', 'commit "login new feature added"',
        'commit "login added"', "search login", 'search "login feature"',
        'search "login login"', 'search --author="Ada Lee"',
    ]),
    "2-4": ("같은 이력에서 LOG, PATH, ANCESTORS 비교", MERGED + [
        "log", "path 00000002 00000003", "ancestors 00000004",
    ]),
    "2-5": ("경로 없음, 자기 경로, 조상 없음, 잘못된 ID", MERGED + ISLAND + [
        "path 00000001 00000005", "path 00000001 00000001",
        "ancestors 00000001", "path 00000001 deadbeef",
    ]),
    "3-1": ("병합 커밋에서 루트까지의 조상 관계", MERGED + [
        "ancestors 00000004", "ancestors 00000003", "ancestors 00000002", "ancestors 00000001",
    ]),
    "3-2": ("연속 병합 후 부모 우선 출력", CASES["1-3"][1]),
    "3-3": ("같은 길이의 경로 중 선택", MERGED + [
        "path 00000004 00000001", "path 00000002 00000003",
    ]),
    "3-4": ("작성자 정렬에서 같은 이름의 순서", [
        "init B", "commit first", "init A", "commit second", "commit third",
        "log", "log --sort-by=author",
    ]),
    "3-5": ("단어 순서와 연속성", [
        "init Ada", 'commit "login feature added"', 'commit "feature login added"',
        'commit "login new feature added"', 'commit "login added"',
        "search login", 'search "login feature"', 'search "feature login"',
    ]),
    "4-1": ("짧은 이력에서 경로와 검색 결과 수 비교", [
        "init A", 'commit "item rare"', "commit item", "commit item",
        "path 00000002 00000003", "log", "search rare", "search item",
    ]),
    "4-2": ("현재 PATH가 허용하는 이동 방향", MERGED + [
        "path 00000001 00000004", "path 00000004 00000001",
        "path 00000002 00000003", "path 00000004 00000004",
    ]),
    "4-3": ("현재 기본 로그와 작성자순 로그 비교", MERGED + [
        "log", "log --sort-by=author",
    ]),
    "4-4": ("새 세션에서 ID 발급 순서 비교", ["init A", "commit same", "commit same"]),
}


def run_case(case: str, directory: Path, raw: bool = False, explain: bool = False) -> None:
    """일반 화면과 해설 화면을 분리해 실제 응답에 해설을 섞지 않는다."""
    title, commands = REVIEW_CASES[case] if case in REVIEW_CASES else CASES[case]
    prefix = {"diff": "5-1 ", "merge": "5-2 ", "benchmark": "5-3 "}.get(case, "")
    label = case if raw else prefix + case
    print(f"\n=== {label}  {title} ===", flush=True)
    if case == "4-4":
        for author in ("A", "B"):
            print(f"\n[세션 {author}]")
            run_session(case, directory, [f"init {author}", *commands[1:]], raw, explain)
        return
    run_session(case, directory, commands, raw, explain)


def run_session(case, directory, commands, raw, explain):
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
    if explain:
        from review.display import show_cli
        show_cli(case, pairs)
        return
    for command, reply in pairs:
        if not raw:
            print()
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
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--raw", action="store_true", help="명령 사이의 빈 줄 없이 출력")
    modes.add_argument("--explain", action="store_true", help="기존 해설과 내부 상태, 설계 실험 보기")
    args = parser.parse_args()
    if args.case == "review":
        cases = [case for case in CASES if case.startswith("1-")] + list(QUESTIONS) + list(bonuses)
    elif args.case == "all":
        cases = list(CASES)
    else:
        cases = [args.case]
    with TemporaryDirectory(prefix="mini-git-demo-") as directory:
        for index, case in enumerate(cases):
            if args.explain and case in QUESTIONS:
                show_question(case)
            else:
                run_case(bonuses.get(case, case), Path(directory), args.raw, args.explain)
            if args.step and index + 1 < len(cases):
                if input("\nEnter로 다음 문항 진행, q로 종료 > ").strip().lower() == "q":
                    break


if __name__ == "__main__":
    main()

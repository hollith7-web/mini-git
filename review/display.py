"""문항에 필요한 실제 CLI 출력만 골라 상태 변화와 함께 표시한다."""

import re

from contextlib import redirect_stdout
from io import StringIO

from mini_git.cli import execute
from mini_git.repository import Repository
from .questions import QUESTIONS, number, sequence, state, topology


def make_repo():
    repo = Repository()
    repo.init("Alice Kim")
    repo.branch("island")
    repo.commit("Initial commit")
    repo.branch("feature")
    repo.switch("feature")
    repo.init("Bora Park")
    repo.commit("Add login feature")
    repo.switch("main")
    repo.init("Ada Lee")
    repo.commit("Add payment feature")
    repo.merge("feature")
    return repo


def show_question(case):
    title, explain, takeaway = QUESTIONS[case]
    print(f"\n=== {case}  {title} ===")
    if case not in {"3-4", "4-1", "4-4"}:
        print("  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성")
    explain(make_repo())
    print("  확인  " + takeaway)


def order(reply):
    return sequence(re.findall(r"^commit ([0-9a-f]+) ", reply, re.M), ", ")


def show_cli(case, pairs):
    # pairs는 main.py를 실제 실행해 얻은 명령과 응답이다.
    # 브랜치 등 CLI에 표시되지 않는 값은 같은 예제를 별도 저장소에 재현한다.
    if case == "1-1":
        print("  질문  INIT 전과 첫 커밋 전의 LOG가 어떻게 다른가?")
        repo = Repository()
        for command, reply in pairs:
            if command == "quit":
                continue
            if command.lower().startswith("init"):
                repo.init("Alice Kim")
                print("  초기화 직후  ", state(repo))
            elif command.startswith("commit"):
                root = repo.commit("Initial commit")
                print(f"  {command}  →  {reply.strip()}  |  부모={root.parents}")
            else:
                print(f"  {command}  →  {reply.strip().splitlines()[0]}")
        repo.init("Bob")
        print(f"  추가 확인  INIT Bob 후 사용자={repo.author}, 첫 작성자={repo.graph.get(repo.head).author}")
        print("  확인  초기화 전에는 명령 거부, 초기화 후에는 빈 로그입니다.")
    elif case in {"1-2", "merge"}:
        print("  질문  어느 브랜치의 끝이 이동하는가?")
        print("  저장소 상태 재현  (숫자는 커밋 번호)")
        repo = Repository()
        for command, reply in pairs:
            action = command.split()[0]
            with redirect_stdout(StringIO()):
                execute(repo, command)
            if command == "branch island" or action in {"quit", "path", "ancestors"}:
                continue
            if case == "merge" and repo.next_id < 4:
                continue
            print(f"  {command:28} {state(repo)}")
            if action == "merge":
                print("  병합 부모 (현재, 대상) =", sequence(repo.graph.get(repo.head).parents, ", "))
        print("  실제 CLI 응답")
        for command, reply in pairs:
            if command.startswith(("ancestors", "path", "merge")):
                print(f"  {command}  →  {reply.strip()}")
        print("  확인  " + ("feature는 2에 남아 다음 커밋 5의 부모가 됩니다."
                           if case == "merge" else "두 브랜치에서 만든 2와 3의 부모는 모두 1입니다."))
    elif case == "1-3":
        print("  질문  두 번 병합한 뒤에도 모든 부모가 먼저 나오는가?")
        repo = make_repo()
        repo.switch("feature")
        repo.commit("Update login")
        repo.switch("main")
        repo.merge("feature")
        actual = order(dict(pairs)["log"])
        if actual != sequence((item.hash for item in repo.log()), ", "):
            raise RuntimeError("CLI와 설명용 그래프의 LOG가 다릅니다.")
        print("  실제 LOG 해시 순서  ", actual)
        print("  같은 이력에서 부모 관계 대조")
        topology(repo)
        print("  확인  5는 2만 기다리고 4는 2와 3을 기다립니다. 6은 4와 5 모두 필요합니다.")
    elif case in {"1-4", "1-5"}:
        print("  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성")
        if case == "1-4":
            print("  질문  최단 경로의 동률과 연결 단절은 어떻게 처리하는가?")
            print("  후보  1 → 2 → 4  /  1 → 3 → 4   (각 2회)  |  5는 독립 루트")
            labels = ["동률", "형제", "역방향", "단절", "시작=끝", "없는 ID"]
        else:
            print("  질문  직접 부모와 전체 조상은 어떻게 다른가?")
            print("  부모 방향  4 → 3 → 1  /  4 → 2 → 1")
            labels = ["병합", "루트"]
        rows = [(cmd, out) for cmd, out in pairs if cmd.startswith(("path", "ancestors"))]
        for label, (cmd, out) in zip(labels, rows, strict=True):
            print(f"  {label}  |  {cmd}  |  {out.strip()}")
        print("  확인  " + ("동률이면 2를 거칩니다. No path와 Unknown commit은 다릅니다."
                           if case == "1-4" else "공통 조상 1은 한 번만 나오고 시작점 4는 빠집니다."))
    elif case == "1-6":
        print("  질문  SEARCH와 LOG는 결과 수와 순서가 어떻게 다른가?")
        print("  작성자  1 Alice Kim  /  2 Bora Park  /  3, 4 Ada Lee")
        print("  메시지  2 Add login feature  /  3 Add payment feature")
        for command, reply in pairs:
            if command.startswith(("search", "log")):
                print(f"  {command:27} →  {order(reply) if reply.startswith('commit ') else reply.strip()}")
        print("  확인  역순 문구는 탈락합니다. 작성자순에서도 Ada의 3 다음은 4입니다.")
    else:
        if case == "diff":
            print("  질문  어느 줄이 유지·삭제·추가되는가?")
        else:
            print("  질문  입력이 늘 때 두 정렬의 실행 시간은 얼마나 달라지는가?")
        command, reply = pairs[0]
        print("mini-git> " + command)
        print(reply, end="")
        if case == "diff":
            print("  확인  공백은 유지, -는 이전 파일에서 삭제, +는 새 파일에 추가입니다.")
        else:
            samples = [line.split() for line in reply.splitlines()[2:]]
            first, last = samples[0], samples[-1]
            if all(float(value) > 0 for value in first[1:]):
                print(f"  이번 측정  입력 {first[0]} → {last[0]}개  |  "
                      f"병합 {float(last[1])/float(first[1]):.1f}배  "
                      f"삽입 {float(last[2])/float(first[2]):.1f}배")
            print("  확인  같은 입력에서 각 5회 측정한 중앙값입니다. 실행마다 달라집니다.")

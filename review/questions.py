"""평가 문항별로 실제 저장소 값과 그래프 계산 결과를 읽는다."""

from dataclasses import replace

from mini_git.graph import CommitGraph
from mini_git.models import CommandError
from mini_git.repository import Repository
from mini_git.sorting import insertion_sort, merge_sort


def number(value):
    return "없음" if value is None else str(int(value, 16))


def sequence(values, separator=" → "):
    if values is None:
        return "No path"
    return separator.join(number(value) for value in values) or "없음"


def state(repo):
    branches = "  ".join(
        f"{name}={number(tip)}" for name, tip in repo.branches.items() if name != "island"
    )
    return (f"{branches}  |  HEAD={repo.current_branch}({number(repo.head)})"
            f"  |  사용자={repo.author}")


def topology(repo):
    # 실제 LOG 결과를 따라가며 설명용으로 미출력 부모를 다시 센다.
    shown = set()
    for commit in repo.log():
        waiting = [parent for parent in commit.parents if parent not in shown]
        print(f"  출력 {number(commit.hash)}    부모 {sequence(commit.parents, ', '):7}"
              f"   아직 안 나온 부모 {len(waiting)}개")
        shown.add(commit.hash)


def branch_users(repo):
    print("  병합 직후       ", state(repo))
    repo.switch("feature")
    print("  SWITCH feature  ", state(repo))
    previous = repo.graph.get(repo.head)
    print(f"  이전 커밋 {number(previous.hash)}의 작성자 = {previous.author}")
    new = repo.commit("Continue feature")
    print("  COMMIT 후       ", state(repo))
    print(f"  새 커밋 {number(new.hash)}의 부모 = {sequence(new.parents)}, 작성자 = {new.author}")
    repo.init("Kim")
    print("  INIT Kim 후     ", state(repo))
    print(f"  저장된 커밋 {number(new.hash)}의 작성자 = {repo.graph.get(new.hash).author}")


def duplicate(repo):
    graph = repo.graph
    record = graph.get("00000002")
    print(f"  조회 {record.hash} → {record.message}")
    print(f"  등록 전  건수={len(graph.commits)}  다음 번호={repo.next_id}")
    try:
        graph.add(record)
    except ValueError as error:
        print(f"  재등록  {type(error).__name__}  {error}")
    print(f"  등록 후  건수={len(graph.commits)}  다음 번호={repo.next_id}")


def update_index(repo):
    def show(label):
        print(f"  {label}  login → {sequence(repo.index.by_keyword('login', repo.graph), ', ')}")
    show("저장 전")
    item = repo.commit("Login login feature")
    print(f"  저장한 메시지  {number(item.hash)}  {item.message}")
    show("저장 후")
    print("  작성자 Ada Lee →", sequence(repo.index.by_author("Ada Lee"), ", "))
    print("  병합 메시지 merge →", sequence(repo.index.by_keyword("merge", repo.graph)))


def traversals(repo):
    g = repo.graph
    a, b, c, d = g.commits
    print(f"  2의 부모={sequence(g.get(b).parents)}  자식={sequence(g.children[b])}")
    print("  LOG          부모부터 전체 출력  ", sequence((x.hash for x in repo.log()), ", "))
    print("  PATH 2 3     부모와 자식 양쪽    ", sequence(g.shortest_path(b, c)))
    print("  ANCESTORS 4  부모만 따라가기     ", sequence(g.ancestors(d), ", "))


def returns(repo):
    g = repo.graph
    root = next(iter(g.commits))
    repo.switch("island")
    other = repo.commit("Independent root").hash
    print("  함수 설명  ", g.shortest_path.__doc__)
    print("  단절 1→5   ", g.shortest_path(root, other))
    print("  자기 1→1   ", g.shortest_path(root, root))
    print("  1의 조상   ", g.ancestors(root))
    try:
        g.shortest_path(root, "deadbeef")
    except CommandError as error:
        print("  미등록     ", type(error).__name__, error)


def dag(repo):
    g = repo.graph
    a, b, c, d = g.commits
    for parent in g.get(d).parents:
        print("  부모 따라가기  ", sequence([d, parent, *g.get(parent).parents]))
    try:
        g.add(replace(g.get(a), hash="X", parents=("X",)))
    except CommandError as error:
        print("  X의 부모를 X로 등록 시도 →", type(error).__name__, error)
    print("  거부 후 X가 그래프에 있는가?", "X" in g.commits)


def kahn(repo):
    repo.switch("feature")
    repo.commit("Update login")
    repo.switch("main")
    repo.merge("feature")
    # 실제 반환 순서에 따라 각 자식의 남은 부모 수를 재계산한다.
    remaining = {key: len(item.parents) for key, item in repo.graph.commits.items()}
    ready = [key for key, count in remaining.items() if count == 0]
    print("  5의 부모는 2, 6의 부모는 4와 5입니다.")
    print("  LOG에서 재구성한 대기열  (왼쪽부터 출력)")
    for item in repo.log():
        ready.remove(item.hash)
        changes = []
        for child in repo.graph.children[item.hash]:
            before = remaining[child]
            remaining[child] -= 1
            if remaining[child] == 0:
                ready.append(child)
            changes.append(f"{number(child)}번 {before}→{remaining[child]}")
        waiting = sequence(ready, ", ") if ready else ""
        print(f"  {number(item.hash)} 출력  |  대기 [{waiting}]  |  " + (",  ".join(changes) or "끝"))


def paths(repo):
    g = repo.graph
    a, b, c, d = g.commits
    print("  4의 이웃을 읽는 순서  ", sequence(g._neighbors(d), ", "))
    print("  4까지 최소 이동 횟수  ", "  ".join(
        f"{number(key)}번={len(g.shortest_path(key, d)) - 1}" for key in g.commits))
    print("  1의 다음 후보별 경로")
    for neighbor in g._neighbors(a):
        path = [a, *g.shortest_path(neighbor, d)]
        print(f"    {sequence(path)}  ({len(path)-1}회)")
    print("  실제 선택  ", sequence(g.shortest_path(a, d)))
    print("  형제 2→3   ", sequence(g.shortest_path(b, c)))


def stable(repo):
    items = [("B", 1), ("A", 2), ("A", 3)]
    print("  (정렬 키, 입력 순번)")
    print("  입력             ", items)
    for sort in (merge_sort, insertion_sort):
        print(f"  {sort.__name__:15}", sort(items, key=lambda pair: pair[0]))
    print("  정렬 후 원본     ", items)


def phrases(repo):
    index = repo.index
    for word in ("add", "login", "feature"):
        print(f"  {word:8} 후보  ", sequence(index.keywords[word], ", "))
    print("  두 단어의 공통 후보 메시지  ", repo.graph.get("00000002").message)
    for phrase in ("login feature", "feature login"):
        print(f"  {phrase:14} 결과  ", sequence(index.by_keyword(phrase, repo.graph)))


class MeasuredGraph(CommitGraph):
    """데모에서만 이웃을 실제로 조회한 서로 다른 커밋 수를 센다."""

    def __init__(self):
        super().__init__()
        self.inspected = set()

    def _neighbors(self, commit_hash):
        self.inspected.add(commit_hash)
        return super()._neighbors(commit_hash)


def scale(repo):
    print("  일자 이력의 마지막 두 커밋 사이를 조회합니다.")
    print("  커밋 수   PATH 이동   이웃 조회 정점   LOG 건수   희귀어   흔한 단어")
    for count in (100, 1000):
        sample = Repository()
        graph = MeasuredGraph()
        sample.graph = graph
        sample.init("A")
        sample.commit("item rare")
        for _ in range(count - 1):
            sample.commit("item")
        last = graph.get(sample.head)
        path = graph.shortest_path(last.parents[0], last.hash)
        log_count = sum(1 for commit in sample.log())
        rare = list(sample.index.by_keyword("rare", graph))
        common = list(sample.index.by_keyword("item", graph))
        print(f"  {len(graph.commits):7}   {len(path)-1:9}   {len(graph.inspected):14}"
              f"   {log_count:8}   {len(rare):6}   {len(common):9}")
    print("  병목  한 칸 이동에도 PATH가 연결된 이력을 모두 훑습니다.")
    print("  개선안  출발점의 거리가 정해지면 탐색을 멈추고 미방문 이웃은 건너뜁니다.")


def parent_only(repo):
    a, b, c, d = repo.graph.commits
    print("  요청    현재 PATH       변경 후 예상 (부모 방향만)")
    for start, end, expected in [(a,d,"No path"), (d,a,"4 → 2 → 1"),
                                 (b,c,"No path"), (d,d,"4")]:
        result = sequence(repo.graph.shortest_path(start, end))
        print(f"  {number(start)}→{number(end)}     {result:15} {expected}")


def author_order(repo):
    for label, order in [("현재 기본", None), ("현재 작성자순", "author")]:
        print(" ", label, " → ".join(f"{number(x.hash)}({x.author})" for x in repo.log(order)))
    from .author_order import author_first
    result = author_first(repo.graph)
    print("  제안 코드 실행", " → ".join(f"{number(x.hash)}({x.author})" for x in result))


def sessions(repo):
    for author in ("A", "B"):
        sample = Repository()
        sample.init(author)
        first = sample.commit("same")
        second = sample.commit("same")
        print(f"  세션 {author}  {first.hash} → {second.hash}  둘째의 부모={second.parents[0]}")
    print("  변경 후 예상  난수 후보 A, A, B → 둘째 A를 거부하고 B로 재시도")


# 함수는 데모 전용이다. 4번 문항에서 구현되지 않은 동작은 예상으로 표시한다.
QUESTIONS = {
    "2-1": ("HEAD와 현재 사용자는 어떻게 다른가?", branch_users, "SWITCH는 위치만, INIT은 다음 작성자만 바꿉니다."),
    "2-2": ("같은 해시를 다시 넣을 수 있는가?", duplicate, "중복 예외 전후의 건수와 다음 번호를 비교하세요."),
    "2-3": ("커밋 직후 검색할 수 있는가?", update_index, "login이 두 번 있어도 새 ID는 한 번만 등록됩니다."),
    "2-4": ("같은 그래프에서 무엇을 다르게 읽는가?", traversals, "쉼표는 출력 순서입니다. 화살표만 실제 이동이며 2와 3은 형제입니다."),
    "2-5": ("함수의 반환값과 예외는 어떻게 다른가?", returns, "None, 한 원소 목록, 빈 목록, 예외를 구분하세요."),
    "3-1": ("순환을 어떻게 예방하는가?", dag, "자기 참조는 새 커밋을 넣기 전 부모 조회에서 막힙니다."),
    "3-2": ("왜 5가 4보다 먼저 나오는가?", kahn, "2를 꺼내면 5는 준비되고 4는 3을 기다립니다."),
    "3-3": ("가장 먼저 발견한 이웃을 고르는가?", paths, "거리부터 비교하고 동률일 때 사전순으로 고릅니다."),
    "3-4": ("같은 정렬 키의 순서는 유지되는가?", stable, "두 정렬에서 A의 순번 2, 3과 원본을 확인하세요."),
    "3-5": ("단어가 같으면 문구도 일치하는가?", phrases, "후보가 같아도 순서가 다르면 탈락합니다."),
    "4-1": ("일자 이력이 10배가 되면?", scale, "실제 개수입니다. 응답 시간이나 메모리 측정값은 아닙니다."),
    "4-2": ("부모 방향만 허용하면?", parent_only, "현재는 양방향입니다. 오른쪽은 설계 변경 예상입니다."),
    "4-3": ("작성자순에도 부모 우선 조건을 넣으면?", author_order, "4도 Ada지만 부모 2가 나오기 전에는 선택할 수 없습니다."),
    "4-4": ("카운터를 난수 ID로 바꾸면?", sessions, "현재 두 세션은 같은 번호를 발급합니다. 난수 재시도는 제안입니다."),
}

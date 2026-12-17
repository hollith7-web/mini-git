# Mini Git 동료평가 문항별 상세 답변

## 동료평가 시작하기

### 발표자 PC에서 바로 실행하기

**프로젝트 폴더 주소**

```text
C:\Users\Adohi\Documents\Codex\2026-12-08\new-chat\outputs
```

PowerShell을 열고 아래 두 줄을 그대로 붙여넣으면 위 폴더로 이동해 전체 시연을 시작합니다. **Enter**로 다음 문항에 넘어가고, **q → Enter**로 종료합니다.

```powershell
Set-Location -LiteralPath 'C:\Users\Adohi\Documents\Codex\2026-12-08\new-chat\outputs'
python demo.py --step
```

다른 PC에서는 아래 1단계에서 저장소를 받은 폴더를 사용하세요.

**추천 진행 순서**는 PowerShell에서 `python demo.py --step`으로 기능 6개와 보너스 3개를 보여 주고, 평가자가 요청한 입력은 `python main.py`에서 직접 실행한 뒤, 마지막에 자동 테스트 결과를 확인하는 것입니다. 화면 왼쪽에는 이 답변서를, 오른쪽에는 PowerShell을 열어 두면 문항과 출력을 함께 볼 수 있습니다.

### 1. 실행할 폴더에서 PowerShell 열기

**이미 파일을 받았다면** Windows 파일 탐색기에서 `main.py`, `mini_git` 폴더, `demo.py`, `README.md`, `docs`, `tests`가 함께 보이는 폴더를 엽니다. 탐색기 주소 표시줄에 `powershell`을 입력하고 Enter를 누르면 그 폴더에서 PowerShell이 열립니다. 이 문서가 들어 있는 `docs` 폴더를 열었다면 한 단계 위로 올라가세요.

**처음 받는다면** [GitHub 저장소](https://github.com/hollith7-web/mini-git)에서 **Code → Download ZIP**을 누르고 압축을 푼 뒤 위 방법으로 엽니다. Git이 설치돼 있다면 원하는 상위 폴더에서 PowerShell을 열고 아래 두 줄로 받을 수도 있습니다.

```powershell
git clone https://github.com/hollith7-web/mini-git.git
Set-Location .\mini-git
```

다음 두 명령으로 Python **3.10 이상**과 파일 위치를 확인합니다. 추가 패키지 설치는 필요 없습니다.

```powershell
python --version
Get-ChildItem -Name
```

### 2. 전체 시연을 문항마다 멈춰서 진행하기

PowerShell의 `PS ...>`에 아래 한 줄을 입력합니다.

```powershell
python demo.py --step
```

첫 화면에 `=== 1-1  초기화와 첫 커밋 ===`이 보입니다. 맨 처음 `log`에서 나오는 `Repository not initialized`는 초기화 전 동작을 보여 주는 의도된 결과입니다. 이어서 `init`이 main과 Alice Kim을 설정하고 첫 커밋을 만듭니다.

각 문항의 `mini-git>` 뒤에는 시연 도구가 보낸 명령이, 다음 줄에는 `main.py`의 실제 출력이 표시됩니다. 문항이 끝나면 결과를 설명하고 **Enter**로 넘어갑니다. 중간에 끝내려면 **q → Enter**를 누릅니다. 각 시연은 새 세션에서 필요한 이력을 자동으로 만듭니다.

| 보여 줄 내용 | PowerShell에서 따로 실행할 명령 |
| --- | --- |
| 9개 시연을 멈춤 없이 한 번에 실행 | `python demo.py` |
| 초기화와 브랜치 전환 | `python demo.py 1-1`, `python demo.py 1-2` |
| 부모 우선 로그, 최단 경로, 조상 | `python demo.py 1-3`, `python demo.py 1-4`, `python demo.py 1-5` |
| 키워드·작성자 검색과 정렬 | `python demo.py 1-6` |
| 파일 비교, 병합, 정렬 성능 측정 | `python demo.py diff`, `python demo.py merge`, `python demo.py benchmark` |

### 3. 평가자가 요청한 명령 직접 입력하기

자동 시연을 끝내고 `PS ...>`가 보이면 다음 명령으로 빈 저장소에서 시작합니다.

```powershell
python main.py
```

프롬프트가 `mini-git>`로 바뀌면 아래 명령을 한 줄씩 입력합니다. 직접 실행하는 세션에서는 앞서 시연한 커밋을 새로 만들어야 합니다.

```text
init "Alice Kim"
commit "Initial commit"
branch feature
switch feature
commit "Add login feature"
log
path 00000001 00000002
search login
quit
```

로그에서 1이 2보다 먼저 나오고, 경로는 `00000001 -> 00000002`, 검색 결과는 두 번째 커밋 한 건입니다. `quit`을 입력하면 PowerShell로 돌아옵니다. 병합과 경로 동률까지 직접 보여 주려면 새로 `python main.py`를 실행하고 [전체 재현 예제](../README.md#재현-예제)를 사용하세요.

### 4. 자동 테스트 결과 확인하기

같은 폴더의 `PS ...>`에서 실행합니다.

```powershell
python -B -m unittest discover -s tests -v
```

마지막에 `Ran 13 tests`와 `OK`가 표시되면 13개 테스트가 모두 통과한 것입니다. `Unknown command: PYTHON`이 뜨면 `mini-git>`에서 `quit`으로 나온 뒤 다시 실행하세요. `can't open file`이 뜨면 1단계의 파일 목록을 확인하세요.

처음 코드를 읽는다면 [명령 한 줄을 따라가는 연습](../README.md#first-read)에서 시작하세요. `COMMIT "B"`를 입력한 뒤 브랜치, 그래프, 검색 결과가 어떻게 달라지는지 단계별로 확인할 수 있습니다.

## 먼저 이해할 용어와 공통 예제

[커밋과 DAG](#dag) · [Kahn 위상 정렬 단계별 풀이](#kahn) · [기능 시연](#part1) · [코드 구조](#part2) · [알고리즘](#part3) · [설계 변경](#part4) · [보너스](#part5)

<a id="dag"></a>

**커밋**은 한 시점에 남긴 작업 기록입니다. 여기서는 메시지·작성자·시각·부모와 식별자(ID)를 저장합니다. **브랜치**는 작업의 끝을 가리키는 이름이고, **HEAD**는 지금 선택한 브랜치를 통해 그 끝을 찾게 해 줍니다. 예를 들어 main의 끝이 4이고 feature의 끝이 2라면, feature로 전환한 뒤 새 작업은 2에서 이어집니다. [커밋 필드 · models.py L13–22](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22) [브랜치 선택과 끝 조회 · repository.py L34–52](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L52)

### 커밋 네 개로 그래프 읽기

Alice가 첫 기록 1을 만듭니다. 그 상태에서 Bora가 로그인 기능 2를, Ada가 결제 기능 3을 따로 만듭니다. Ada가 둘을 합친 기록이 4입니다. 아래 화살표는 **새 커밋에서 그 기반이 된 부모로** 향합니다.

```text
               ┌──→ 3 (결제) ───┐
4 (병합) ──────┤                 ├──→ 1 (시작)
               └──→ 2 (로그인) ─┘
```

| 용어 | 뜻 | 그림에서 찾기 |
| --- | --- | --- |
| 그래프, 정점, 간선 | 대상과 관계를 모아 놓은 구조가 그래프입니다. 대상 하나는 정점, 두 대상의 연결 하나는 간선입니다. | 커밋 4개가 정점이고 화살표 4개가 간선입니다. |
| 부모와 자식 | 새 기록의 직접적인 기반이 부모이고, 그 부모를 기반으로 만든 기록이 자식입니다. | 4의 부모는 3과 2입니다. 1의 자식은 2와 3입니다. |
| 루트와 조상 | 부모가 없는 시작점이 루트입니다. 부모를 한 번 이상 따라가서 만나는 모든 기록이 조상입니다. | 1은 루트이면서 4의 조상입니다. 4의 직접 부모에 1은 없습니다. |
| 경로와 거리 | 연결을 따라 이동한 순서가 경로이고, 지나는 간선 수의 최솟값이 이 과제에서의 거리입니다. | 4→2→1은 정점 세 개를 거쳐 두 번 이동하므로 거리는 2입니다. |
| 방향과 순환 | 방향은 화살표를 따라 이동할 수 있는 쪽입니다. 그 방향을 지키며 한 번 이상 이동해 출발점으로 돌아오면 순환입니다. | 4에서 어느 쪽으로 출발해도 1에서 멈춥니다. |

**DAG**는 **Directed Acyclic Graph**, 한국어로 **방향성 비순환 그래프**입니다. Directed는 각 관계에 방향이 있다는 뜻이고 Acyclic은 화살표를 따라 원점으로 돌아오는 길이 없다는 뜻입니다. 병합 때문에 두 길이 1에 다시 모여도 1에서 4로 돌아가는 화살표가 없으므로 DAG입니다. 부모를 여러 개 둘 수 있는 이유도 여기에 있습니다. [기존 부모 확인과 연결 등록 · graph.py L23–36](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L36)

### 왜 명령마다 화살표를 다르게 읽을까?

| 물어보는 것 | 따라가는 방향 | 예제의 답 |
| --- | --- | --- |
| ANCESTORS 4 — 무엇을 바탕으로 만들었나? | 자식에서 부모로 | 3, 1, 2 |
| LOG — 무엇부터 보여줘야 하나? | 부모를 출력한 뒤 그 자식의 대기 조건을 갱신 | 1, 2, 3, 4 |
| PATH 2 3 — 두 기록은 얼마나 가까운가? | 부모와 자식 양쪽으로 이동 | 2→1→3 |

무엇을 먼저 보여줄지 정하는 **위상 정렬**은 모든 선행 조건을 지키는 순서를 구하는 방법입니다. **Kahn(칸) 알고리즘**은 그 순서를 구하는 한 방법입니다. 매번 “기다리는 부모가 0개인 커밋을 하나 출력한다”는 규칙을 반복합니다. [3-2에서 큐가 바뀌는 다섯 단계 보기](#kahn) [부모 우선 로그 · graph.py L38–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55) [조상 · graph.py L57–72](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72) [최단 경로 · graph.py L74–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L114)

### 답변에서 자주 쓰는 표기

- **큐(Queue)**는 먼저 넣은 것을 먼저 꺼냅니다. 이를 FIFO라고 합니다. **스택(Stack)**은 마지막에 넣은 것을 먼저 꺼냅니다. 이를 LIFO라고 합니다. [BFS의 큐](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97) [조상 탐색의 스택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L60-L72)
- **시간복잡도**는 입력이 커질 때 필요한 연산량의 증가율이고 **공간복잡도**는 필요한 메모리의 증가율입니다. O(1)은 입력 개수와 무관한 수준, O(n)은 개수에 비례하는 수준, O(n²)은 두 배가 될 때 약 네 배로 증가하는 수준입니다. O(n log n)은 n개를 처리하는 단계를 약 log₂n번 반복할 때 나타납니다.
- **V**는 커밋 수, **E**는 부모 연결 수, **n**은 정렬할 항목 수, **k**는 검색 결과 수입니다. 위 그림에서는 V=4, E=4입니다. 저장된 부모 목록과 자식 목록은 같은 관계를 양쪽에서 읽기 위한 표현입니다. [저장 구조 · graph.py L11–16](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L11-L16) [자식 목록 갱신 · graph.py L32–36](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L32-L36)

## 문항별 답변 활용법

각 문항의 **발표 답변**을 먼저 읽으세요. 문장 안에서 밑줄 친 동작이나 조건을 누르면 GitHub에서 그 부분의 코드가 강조됩니다. 예를 들어 PATH에서 [거리를 계산하는 부분](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)과 [동률을 처리하는 부분](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)은 서로 다른 줄에 있습니다.

| 구분 | 평가 중 확인하는 방법 |
| --- | --- |
| 프로그램이 자동 처리하는 일 | 시연 파일이 입력을 보내고 Mini Git이 커밋 ID 발급, 탐색, 검색과 정렬을 수행합니다. 자동 테스트는 지정한 기대 결과와 실제 반환값을 비교합니다. |
| 사람이 확인하는 일 | 시연에서는 출력된 해시와 부모 관계를 대조하고, 같은 거리의 두 경로 중 선택된 이유를 설명합니다. 성능은 입력 크기별 변화 추세를 읽습니다. 시연 중 명령이 끝났다는 사실만으로 채점이 끝나지는 않습니다. |
| 항목 4의 설계 제안 | 현재 실행 화면을 먼저 확인한 뒤, 가정을 바꿨을 때 예상되는 값과 바꿀 코드를 설명합니다. 링크는 현행 동작의 근거입니다. |

**실행 기록 읽는 법** — 2026년 12월 16일 실행한 예시입니다. 커밋 시각은 UTC로 표시되고 정렬 측정값은 실행마다 달라집니다. 항목 1과 보너스는 실제 시연 화면을, 항목 2~4는 같은 구현을 PowerShell에서 직접 호출해 얻은 관찰값을 실었습니다. 각 명령은 저장소 루트에서 독립적으로 실행할 수 있습니다. 항목 4의 가정에 따른 변화는 예상 결과로 표시했습니다.

구현 설명 중에는 저장소와 색인에 `1-2`와 `1-6`, 위상 정렬에 `1-3`, BFS에 `1-4`, 조상 탐색에 `1-5`를 다시 실행하면 됩니다. 항목 4는 현재 실행 결과를 기준으로 제안한 변경의 예상 결과를 설명합니다.

평가표의 10~11쪽 순서에 맞춰 질문의 요지를 옮겼습니다. 항목 1~4는 각각 6·5·5·4문항이고, 항목 5는 보너스 크레딧입니다. 답변의 숫자 1~5는 CLI 해시에서 앞의 0을 뺀 값입니다. 명령에는 전체 해시를 입력합니다. 실습은 [README의 복사용 명령과 전체 출력](../README.md#재현-예제)을 사용합니다.

**공통 사례.** [Alice가 1을 만들고 Bora와 Ada가 각각 2와 3을 만듭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L12-L21). 2와 3은 모두 1에서 출발합니다. [main에서 feature를 병합](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L22-L23)하면 4의 [부모 순서는 3, 2](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86)입니다. [첫 커밋 전에 만든 island](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L12)에서 새로 커밋하면 [부모 없는 루트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)가 생깁니다. 단, [연속 병합 시연](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)의 5는 feature에서 2에 이어 만든 커밋입니다.

코드 블록은 접어 두었습니다. 문맥을 더 보려면 **현재 코드 펼치기**를 여세요. 항목 4의 링크는 변경을 검토할 현행 코드에 연결됩니다. 설계 제안과 예상 결과는 아직 구현되지 않은 내용입니다.

[기능 시연](#part1) · [구조와 책임](#part2) · [알고리즘](#part3) · [설계 변경](#part4) · [보너스](#part5)

```text
main ────→ 4 ──→ 3 ──→ 1
           └───→ 2 ──→ 1  (같은 루트)
feature ───────→ 2
island ────────→ 5         (독립 루트)
```

아래 명령을 새 세션에서 한 줄씩 실행하면 1~4가 만들어집니다. 1-6의 검색·정렬을 마친 뒤 `switch island`와 `commit "Independent root"`를 실행하면 5가 생깁니다.

```text
init "Alice Kim"
branch island
commit "Initial commit"
branch feature
switch feature
init "Bora Park"
commit "Add login feature"
switch main
init "Ada Lee"
commit "Add payment feature"
merge feature
```

<a id="part1"></a>

## 항목 1. CLI 기능 시연

### 1-1. INIT 후 main, HEAD, 작성자가 올바르게 설정되는가?

> **발표 답변** — 첫 `INIT "Alice Kim"`은 [빈 main 브랜치를 만들고 작성자를 저장합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32). HEAD 역할을 하는 [현재 브랜치 이름은 main](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L23)이고, 그 이름으로 읽은 [마지막 커밋은 아직 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다. 그래서 [LOG에는 No commits](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)가 나옵니다. 첫 커밋은 [부모가 없는 루트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)가 됩니다. 이후 INIT은 [기존 이력을 유지하고 다음 커밋의 작성자만 바꿉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32).

**관련 함수** [Repository.__init__, Repository.init, Repository.head · repository.py L17–37](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L37) [execute · cli.py L85–92](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L85-L92)

**용어 풀이**

세션은 프로그램을 시작해 종료할 때까지의 한 번의 실행입니다. 초기화는 이 세션에 [첫 브랜치와 사용자를 준비하는 작업](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32)입니다. [None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L30)은 브랜치가 아직 가리킬 커밋이 없다는 값입니다.

**동작 원리.** 새 세션에서 `init "Alice Kim"`을 실행하면 [`Current branch: main`, `Current user: Alice Kim`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L85-L92)이 표시됩니다. 내부 상태는 [`current_branch == "main"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L23), [`branches["main"] is None`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32)입니다. 브랜치는 이미 선택돼 있고 첫 커밋을 기다리는 상태입니다. 이때 `log`는 [`No commits`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)입니다.

**후속 확인.** [첫 커밋의 부모 튜플](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L72-L76)은 비어 있고 작성자는 Alice Kim입니다. 이후 `init "Ada Lee"`를 실행하면 [다음 커밋부터 작성자가 바뀝니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32). 기존 커밋의 작성자는 [생성 당시 값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)으로 유지됩니다.

**추가 설명.** 초기화 전후에 같은 LOG를 실행해 보세요. 처음에는 [`Repository not initialized`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L78-L79), 초기화 직후에는 [`No commits`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)가 나옵니다. 첫 상태는 저장소 명령을 실행할 수 없고, 둘째 상태는 유효한 저장소에 기록이 0건인 상태입니다. [`init`의 반환값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32)은 첫 호출이면 True, 재호출이면 False여서 CLI가 [초기화와 작성자 변경을 구분합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L85-L92). [오류 복구 검사 · test_mini_git.py L74–92](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L74-L92)

<details>
<summary>현재 코드 펼치기 · mini_git/repository.py 26–37행</summary>

```python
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
```

</details>

```powershell
python .\demo.py 1-1
```

**실행 결과**

```text
=== 1-1  초기화와 첫 커밋 ===
mini-git> log
Repository not initialized
mini-git> iNiT "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> log
No commits
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> log
commit 00000001 (Alice Kim, 2026-12-16 04:52:28.844697+00:00)
Initial commit
mini-git> quit
```

[첫 log의 오류](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L78-L79)는 초기화 전 상태를 보여 줍니다. 같은 명령이 초기화 직후에는 [No commits](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)로, 첫 커밋 뒤에는 Alice Kim의 기록 한 건으로 바뀝니다.

초기화 전 오류 → main과 Alice Kim 설정 → 빈 로그 → 첫 커밋 순서로 확인합니다.

### 1-2. BRANCH, SWITCH 후 COMMIT은 선택한 브랜치에 반영되는가?

> **발표 답변** — `BRANCH feature`는 [현재 커밋의 해시를 새 이름에 복사합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48). 이때 main과 feature는 모두 1을 가리킵니다. `SWITCH feature`로 [선택한 이름을 바꾼 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) 커밋하면 [feature만 2로 이동합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68). [main으로 돌아와 3을 만들면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L13-L21) 2와 3은 각각 [직전 브랜치 끝인 1을 부모로 기록합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76). 두 커밋의 조상이 모두 1인지는 [ANCESTORS 두 번으로 확인합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L30-L32).

**관련 함수** [Repository.branch, Repository.switch · repository.py L44–52](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L52) [Repository._record, Repository.commit · repository.py L54–76](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L76)

**용어 풀이**

브랜치의 끝(tip)은 해당 이름이 가리키는 [마지막 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다. [포인터를 복사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)한다는 말은 두 브랜치가 같은 해시 값을 갖게 한다는 뜻입니다. 둘 중 하나에 새 커밋을 만들면 그 이름에 연결된 값만 바뀝니다.

**동작 원리.** 1에서 `branch feature`를 실행하면 [main과 feature가 모두 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)을 가리킵니다. HEAD는 main입니다. [`switch feature`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) 후 커밋하면 출력은 `[feature 00000002] Add login feature`이고 [feature만 2로 이동](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)합니다. main으로 돌아와 만든 [3의 부모가 여전히 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)이라는 점이 두 포인터의 독립성을 보여줍니다.

**판정 포인트.** 2와 3 사이의 경로는 [`2 → 1 → 3`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)입니다. [브랜치를 만들 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48) 커밋을 복제했다면 이 공통 부모 관계를 그대로 설명할 수 없습니다. [분기 시연 검증 · test_mini_git.py L45–72](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L72)

**추가 설명.** [브랜치별 끝](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)을 차례로 적으면 `(main, feature) = (1, 1) → (1, 2) → (3, 2) → (4, 2)`입니다. [SWITCH 자체](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52)는 두 값 모두 보존합니다. 존재하지 않는 이름으로 전환을 시도하면 [이름 확인 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L39-L42)에서 예외가 발생하므로 다음 커밋은 직전 브랜치에 기록됩니다. [브랜치별 끝 검증 · test_mini_git.py L93–112](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112)

<details>
<summary>현재 코드 펼치기 · mini_git/repository.py 44–52행</summary>

```python
def branch(self, name: str) -> None:
    """현재 끝의 해시만 복사한다. 새 브랜치로 이동하려면 SWITCH를 쓴다."""
    if name in self.branches:
        raise CommandError(f"Branch already exists: {name}")
    self.branches[name] = self.head

def switch(self, name: str) -> None:
    self._branch_tip(name)
    self.current_branch = name
```

</details>

```powershell
python .\demo.py 1-2
```

**실행 결과 발췌**

```text
mini-git> ancestors 00000002
Ancestors: 00000001
mini-git> ancestors 00000003
Ancestors: 00000001
mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003
mini-git> quit
```

[두 커밋의 출력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L58-L59) 앞부분이 각각 [feature 00000002]와 [main 00000003]입니다. [두 ANCESTORS](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72) 결과가 모두 1이므로 3은 2에서 이어진 커밋이 아니라 1에서 갈라진 커밋입니다.

<details>
<summary>저장소 준비부터 종료까지 전체 출력 보기</summary>

```text
=== 1-2  브랜치 전환과 분기 ===
mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> branch island
Created branch: island
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> branch feature
Created branch: feature
mini-git> switch feature
Switched to branch: feature
mini-git> init "Bora Park"
Updated current user.
Current branch: feature
Current user: Bora Park
mini-git> commit "Add login feature"
[feature 00000002] Add login feature
mini-git> switch main
Switched to branch: main
mini-git> init "Ada Lee"
Updated current user.
Current branch: main
Current user: Ada Lee
mini-git> commit "Add payment feature"
[main 00000003] Add payment feature
mini-git> ancestors 00000002
Ancestors: 00000001
mini-git> ancestors 00000003
Ancestors: 00000001
mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003
mini-git> quit
```

</details>

두 커밋의 조상이 모두 1이고 경로가 2 → 1 → 3인지 확인합니다.

### 1-3. LOG에서 부모가 항상 자식보다 먼저 나오는가?

> **발표 답변** — [옵션 없는 LOG](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L90)는 [아직 출력하지 않은 부모가 0개인 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L46)부터 보여 줍니다. 부모를 하나 꺼낼 때마다 [자식이 기다리는 부모 수를 1씩 줄입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 부모가 2와 3인 커밋 4는 2가 나와도 3을 기다립니다. [연속 병합 예제](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)에서는 5가 4보다 먼저 준비되므로 [큐에 들어간 순서대로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55) 1, 2, 3, 5, 4, 6이 출력됩니다.

**관련 함수** [CommitGraph.topological_order · graph.py L38–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55) [Repository.log · repository.py L88–95](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

**용어 풀이**

부모 우선은 부모와 자식의 상대적 순서를 정하는 제약입니다. 시각이 같아도 부모가 먼저 나와야 하고, 서로 조상 관계가 없는 형제끼리는 두 순서가 모두 가능합니다.

**동작 원리.** [병합 직후 `log`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L90)의 해시 순서는 1, 2, 3, 4입니다. 부모 관계마다 위치를 대조합니다. 1이 2와 3보다 앞서고, [2와 3이 모두 4보다 앞섭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 각 커밋의 [작성자·시각·메시지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)도 함께 출력됩니다.

**추가 확인.** 번호 증가순 출력과 구분하려면 README의 [연속 병합 예제](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)를 씁니다. 여기서는 [5가 4보다 먼저 준비](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55)되어 `1, 2, 3, 5, 4, 6`이 나옵니다. 그래도 모든 부모 우선 조건을 만족합니다.

**추가 설명.** 출력에서 각 해시의 위치를 기록한 뒤, 모든 부모 p와 자식 c에 대해 [`position[p] < position[c]`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L167-L170)인지 확인하면 됩니다. 2와 3 사이에는 선후 제약이 없습니다. 로그의 개수와 [서로 다른 해시 수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L146-L148)도 함께 확인해야 부모 조건만 만족한 채 일부 커밋이 누락되는 경우를 잡을 수 있습니다. [부모와 자식의 위치 비교 · test_mini_git.py L155–175](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L175)

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 38–55행</summary>

```python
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
```

</details>

```powershell
python .\demo.py 1-3
```

**실행 결과 발췌**

```text
mini-git> log
commit 00000001 (Alice Kim, 2026-12-16 04:52:29.186519+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-16 04:52:29.186519+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Add payment feature
commit 00000005 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Update login
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Merge branch 'feature'
commit 00000006 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Merge branch 'feature'
mini-git> ancestors 00000006
Ancestors: 00000004, 00000003, 00000001, 00000002, 00000005
mini-git> quit
```

LOG에서 [Update login(5)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)이 첫 병합(4)보다 앞에 나옵니다. 2를 출력한 뒤 [5는 준비](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)되지만 4는 아직 3을 기다립니다. 마지막 6의 조상은 4, 3, 1, 2, 5로 총 다섯 개입니다.

<details>
<summary>저장소 준비부터 종료까지 전체 출력 보기</summary>

```text
=== 1-3  연속 병합과 부모 우선 로그 ===
mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> branch island
Created branch: island
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> branch feature
Created branch: feature
mini-git> switch feature
Switched to branch: feature
mini-git> init "Bora Park"
Updated current user.
Current branch: feature
Current user: Bora Park
mini-git> commit "Add login feature"
[feature 00000002] Add login feature
mini-git> switch main
Switched to branch: main
mini-git> init "Ada Lee"
Updated current user.
Current branch: main
Current user: Ada Lee
mini-git> commit "Add payment feature"
[main 00000003] Add payment feature
mini-git> merge feature
[main 00000004] Merge branch 'feature'
mini-git> switch feature
Switched to branch: feature
mini-git> commit "Update login"
[feature 00000005] Update login
mini-git> switch main
Switched to branch: main
mini-git> merge feature
[main 00000006] Merge branch 'feature'
mini-git> log
commit 00000001 (Alice Kim, 2026-12-16 04:52:29.186519+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-16 04:52:29.186519+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Add payment feature
commit 00000005 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Update login
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Merge branch 'feature'
commit 00000006 (Ada Lee, 2026-12-16 04:52:29.186519+00:00)
Merge branch 'feature'
mini-git> ancestors 00000006
Ancestors: 00000004, 00000003, 00000001, 00000002, 00000005
mini-git> quit
```

</details>

두 번 병합한 예제에서 로그 순서가 1, 2, 3, 5, 4, 6인지 확인합니다. 아래 기본 예제는 첫 병합까지의 순서입니다.

### 1-4. PATH가 최소 간선 경로와 No path를 출력하는가?

> **발표 답변** — PATH는 [부모와 자식을 모두 이웃으로 보고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 목적지에서 [최소 이동 횟수를 계산합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97). 1→2→4와 1→3→4는 둘 다 두 번 이동하므로 [첫 갈림길에서 사전순으로 앞선 2를 선택합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113). 1과 5처럼 연결이 없으면 [No path](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122), 출발지와 목적지가 모두 5면 [5 하나](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86)가 나옵니다. 등록되지 않은 해시는 탐색 전에 [Unknown commit 오류](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)로 구분합니다.

**관련 함수** [CommitGraph.shortest_path · graph.py L81–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L114) [execute · cli.py L116–122](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122)

**용어 풀이**

최단 경로는 이동 횟수가 가장 적은 경로입니다. 사전순은 문자열을 왼쪽부터 비교해 첫 차이가 작은 쪽을 고르는 규칙입니다. 이 구현은 [최단 거리 조건](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)을 만족한 후보에만 사전순을 적용합니다. [3-3 꼬리 질문에서 출발점부터 사전순으로 탐색하는 방법과 비교하기](#path-bfs-alternative)

**동작 원리.** [`path 00000001 00000004`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L37-L41)에는 1→2→4, 1→3→4라는 2간선 경로가 있습니다. 1과 4 사이에 직접 연결이 없으므로 2가 최소입니다. 두 문자열이 처음 달라지는 자리에서 [2가 앞서므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113) 결과는 `00000001 -> 00000002 -> 00000004`입니다.

**경계 사례.** 5까지 만든 뒤 1→5는 [`No path`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L98-L99), 5→5는 [해시 5 하나](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86)입니다. 존재하지 않는 해시를 넣으면 [`Unknown commit`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21) 오류가 나므로 유효한 두 정점이 끊긴 경우와 구별할 수 있습니다.

**추가 설명.** [`path 00000002 00000003`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L37-L41)도 확인합니다. 2→1→3과 2→4→3 모두 두 간선입니다. 첫 번째는 [부모에서 자식으로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 방향을 바꾸고, 두 번째는 자식에서 부모로 방향을 바꿉니다. 이 중 [1이 4보다 앞서므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113) 전자가 선택됩니다. 형제 사이를 이동할 수 있다는 점과 동률 규칙을 한 번에 확인합니다. [모든 최단 후보와 대조 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 90–99행</summary>

```python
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
```

</details>

```powershell
python .\demo.py 1-4
```

**실행 결과 발췌**

```text
mini-git> path 00000001 00000004
Path: 00000001 -> 00000002 -> 00000004
mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003
mini-git> path 00000004 00000001
Path: 00000004 -> 00000002 -> 00000001
mini-git> switch island
Switched to branch: island
mini-git> commit "Independent root"
[island 00000005] Independent root
mini-git> path 00000001 00000005
No path
mini-git> path 00000005 00000005
Path: 00000005
mini-git> path 00000001 deadbeef
Unknown commit: deadbeef
mini-git> quit
```

첫 세 줄은 [두 간선짜리 최단 경로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L114)입니다. [마지막 세 결과](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L39-L41)는 차례대로 연결 단절, 자기 자신까지의 0간선 경로, 미등록 해시 오류입니다. No path와 Unknown commit을 구별해 보여 주세요.

<details>
<summary>저장소 준비부터 종료까지 전체 출력 보기</summary>

```text
=== 1-4  최단 경로, 동률, 연결 단절 ===
mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> branch island
Created branch: island
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> branch feature
Created branch: feature
mini-git> switch feature
Switched to branch: feature
mini-git> init "Bora Park"
Updated current user.
Current branch: feature
Current user: Bora Park
mini-git> commit "Add login feature"
[feature 00000002] Add login feature
mini-git> switch main
Switched to branch: main
mini-git> init "Ada Lee"
Updated current user.
Current branch: main
Current user: Ada Lee
mini-git> commit "Add payment feature"
[main 00000003] Add payment feature
mini-git> merge feature
[main 00000004] Merge branch 'feature'
mini-git> path 00000001 00000004
Path: 00000001 -> 00000002 -> 00000004
mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003
mini-git> path 00000004 00000001
Path: 00000004 -> 00000002 -> 00000001
mini-git> switch island
Switched to branch: island
mini-git> commit "Independent root"
[island 00000005] Independent root
mini-git> path 00000001 00000005
No path
mini-git> path 00000005 00000005
Path: 00000005
mini-git> path 00000001 deadbeef
Unknown commit: deadbeef
mini-git> quit
```

</details>

1 → 2 → 4와 4 → 2 → 1을 확인하고, 마지막 세 조회에서 단절·동일 해시·없는 해시를 구분합니다.

### 1-5. ANCESTORS는 모든 조상을 빠짐없이 출력하는가?

> **발표 답변** — ANCESTORS는 [부모만 따라가며 조상을 찾습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70). 4의 부모가 3과 2이면 [스택에 2를 먼저 넣고 3부터 꺼내므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L70) 방문 순서는 4, 3, 1, 2입니다. 2에서도 1에 닿지만 [이미 방문한 1은 다시 넣지 않습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L68-L70). 결과에서 [시작점 4를 빼면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L71-L72) 3, 1, 2가 남습니다. 부모가 없는 1은 [No ancestors](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)로 표시합니다.

**관련 함수** [CommitGraph.ancestors · graph.py L57–72](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72) [execute · cli.py L124–129](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)

**용어 풀이**

DFS(Depth-First Search, 깊이 우선 탐색)는 한 갈래를 따라가다가 더 진행할 수 없으면 남겨 둔 갈래로 돌아오는 방법입니다. 방문 집합은 이미 처리하기로 예약한 커밋을 기억해 중복을 막습니다.

**동작 원리.** [`ancestors 00000004`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)의 결과는 3, 1, 2입니다. 직접 부모 3·2뿐 아니라 그 부모 1도 포함합니다. [스택에 넣을 때 방문 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70)를 하므로 공통 조상 1은 한 번만 나옵니다. [시작점 4](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L71-L72)와 다른 연결 성분의 5는 조상에 포함되지 않습니다.

**확인 방법.** 출력 순서는 [DFS 방문 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L72)이고 정답 집합은 {1, 2, 3}입니다. 루트 1에 같은 명령을 주면 [`No ancestors`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)입니다.

**추가 설명.** [스택의 오른쪽](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L70)을 꺼내는 방향으로 쓰면 `[4] → [2, 3] → [2, 1] → [2] → []`입니다. 2를 꺼냈을 때 [부모 1은 이미 방문](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L68-L70)했습니다. 방문 집합이 없으면 병합이 반복되는 그래프에서 같은 조상으로 이어지는 경로마다 탐색을 되풀이하게 됩니다. [긴 이력 확인 · test_mini_git.py L185–194](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L185-L194)

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 57–72행</summary>

```python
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
```

</details>

```powershell
python .\demo.py 1-5
```

**실행 결과 발췌**

```text
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002
mini-git> ancestors 00000001
No ancestors
mini-git> quit
```

4의 조상 목록에는 부모 3과 2, [공통 루트 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70)이 한 번씩 나옵니다. 1은 존재하는 커밋이지만 부모가 없어 [No ancestors](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)가 나옵니다.

<details>
<summary>저장소 준비부터 종료까지 전체 출력 보기</summary>

```text
=== 1-5  병합 조상과 공통 루트 ===
mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> branch island
Created branch: island
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> branch feature
Created branch: feature
mini-git> switch feature
Switched to branch: feature
mini-git> init "Bora Park"
Updated current user.
Current branch: feature
Current user: Bora Park
mini-git> commit "Add login feature"
[feature 00000002] Add login feature
mini-git> switch main
Switched to branch: main
mini-git> init "Ada Lee"
Updated current user.
Current branch: main
Current user: Ada Lee
mini-git> commit "Add payment feature"
[main 00000003] Add payment feature
mini-git> merge feature
[main 00000004] Merge branch 'feature'
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002
mini-git> ancestors 00000001
No ancestors
mini-git> quit
```

</details>

공통 루트가 한 번만 표시되는지, 루트 조회에 No ancestors가 나오는지 확인합니다.

### 1-6. 키워드·작성자 검색과 날짜·작성자 정렬이 동작하는가?

> **발표 답변** — 메시지 검색은 [소문자로 바꾼 단어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L38-L44)의 [순서와 연속성](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)을 확인하므로 `SEARCH "LOGIN FEATURE"`는 2만 찾습니다. `SEARCH --author="Ada Lee"`는 [이름이 정확히 일치하는](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34) 3과 4를 찾습니다. [두 LOG 옵션은 모두 병합 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)을 사용합니다. 시연에서 날짜순은 1·2·3·4, 작성자순은 3·4·1·2입니다. Ada의 두 기록은 [키가 같을 때 왼쪽을 먼저 선택하므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) 3, 4 순서를 유지합니다.

**관련 함수** [InvertedIndex.add, InvertedIndex.by_author, InvertedIndex.by_keyword · index.py L20–79](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L79) [Repository.log · repository.py L88–95](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95) [execute · cli.py L131–146](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L131-L146)

**용어 풀이**

토큰은 메시지를 [공백에서 자른 단어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22) 하나입니다. 구문은 [연속한 여러 토큰](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)입니다. 정렬 키는 두 기록의 순서를 결정하기 위해 꺼내는 값으로 여기서는 [시각 또는 작성자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)입니다.

**동작 원리.** 검색은 [조건을 만족한 커밋만 반환](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L131-L146)하고, 정렬은 [전체 커밋의 표시 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)를 바꿉니다. 예를 들어 [작성자 검색](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34)은 Ada의 두 건으로 끝나지만 [작성자 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L95)은 Ada의 두 건 뒤에 Alice와 Bora까지 이어집니다.

| 입력 | 병합 직후의 결과 | 확인 의미 |
| --- | --- | --- |
| `search "LOGIN FEATURE"` | 2 | [소문자 토큰과 연속 구문](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L60-L62)으로 일치 |
| `search --author="Ada Lee"` | 3, 4 | [공백이 있는 작성자명](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L134-L139) 전체가 일치 |
| `log --sort-by=date` | 예제 실행에서 1, 2, 3, 4 | [UTC 생성 시각 오름차순](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L93-L94), 동률이면 생성 순서 |
| `log --sort-by=author` | 3, 4, 1, 2 | Ada, Alice, Bora 순서이며 Ada의 두 커밋은 [생성 순서 유지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) |

[검색 후보와 구문 · index.py L33–79](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L79) [날짜와 작성자 키 · repository.py L88–95](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

**꼬리질문.** `login,`의 [쉼표는 토큰에 남습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22). `search "feature login"`은 예제에서 [순서가 달라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L74-L79) `No matches`입니다. 작성자명은 [대소문자를 구분합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34).

**추가 설명.** [`search "--author=Bob"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L140-L143)은 메시지에 등장한 토큰을 찾고 [`search --author="Bob"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L134-L139)은 작성자명을 찾습니다. 따옴표를 해석한 결과가 같아도 원래 입력의 [옵션 위치](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L38-L44)가 다릅니다. 날짜 정렬은 실제 생성 순서와 우연히 같을 수 있어, [시각을 5초·10초·1초·10초](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L141-L145)로 주입한 테스트로도 비교합니다. 기대 순서는 [03, 01, 02, 04](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L149)입니다. [옵션 회귀 검사 · test_mini_git.py L38–44](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L38-L44) [시각 동률 검사 · test_mini_git.py L139–151](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L139-L151)

<details>
<summary>현재 코드 펼치기 · mini_git/cli.py 131–146행</summary>

```python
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
```

</details>

```powershell
python .\demo.py 1-6
```

**실행 결과 발췌**

```text
mini-git> search login
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
mini-git> search "LOGIN FEATURE"
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
mini-git> search "feature login"
No matches
mini-git> search --author="Ada Lee"
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Merge branch 'feature'
mini-git> log --sort-by=date
commit 00000001 (Alice Kim, 2026-12-16 04:52:29.631265+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Merge branch 'feature'
mini-git> log --sort-by=author
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Merge branch 'feature'
commit 00000001 (Alice Kim, 2026-12-16 04:52:29.631265+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
mini-git> quit
```

[검색 네 건](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L45-L48)의 결과 수를 순서대로 세면 1, 1, 0, 2건입니다. [마지막 두 로그](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)의 순서는 날짜 기준 1·2·3·4, 작성자 기준 3·4·1·2입니다. Ada Lee의 두 기록은 3이 4보다 먼저입니다.

<details>
<summary>저장소 준비부터 종료까지 전체 출력 보기</summary>

```text
=== 1-6  키워드와 작성자 검색, 두 가지 정렬 ===
mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> branch island
Created branch: island
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> branch feature
Created branch: feature
mini-git> switch feature
Switched to branch: feature
mini-git> init "Bora Park"
Updated current user.
Current branch: feature
Current user: Bora Park
mini-git> commit "Add login feature"
[feature 00000002] Add login feature
mini-git> switch main
Switched to branch: main
mini-git> init "Ada Lee"
Updated current user.
Current branch: main
Current user: Ada Lee
mini-git> commit "Add payment feature"
[main 00000003] Add payment feature
mini-git> merge feature
[main 00000004] Merge branch 'feature'
mini-git> search login
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
mini-git> search "LOGIN FEATURE"
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
mini-git> search "feature login"
No matches
mini-git> search --author="Ada Lee"
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Merge branch 'feature'
mini-git> log --sort-by=date
commit 00000001 (Alice Kim, 2026-12-16 04:52:29.631265+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Merge branch 'feature'
mini-git> log --sort-by=author
commit 00000003 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-16 04:52:29.632265+00:00)
Merge branch 'feature'
commit 00000001 (Alice Kim, 2026-12-16 04:52:29.631265+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-16 04:52:29.631265+00:00)
Add login feature
mini-git> quit
```

</details>

검색 결과와 두 로그를 비교합니다. 작성자 정렬에서 [Ada Lee의 3과 4](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37)가 이 순서를 유지합니다.

<a id="part2"></a>

## 항목 2. 코드 구조와 책임

### 2-1. 커밋 저장소, 브랜치, HEAD, 사용자를 어떻게 분리했는가?

> **발표 답변** — [Commit](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)은 작성자와 부모 등 생성 당시의 값을 보관합니다. [CommitGraph](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)는 해시로 커밋과 자식 목록을 찾습니다. 저장소는 [브랜치별 마지막 해시, 현재 브랜치 이름, 다음 작성자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24)를 따로 관리합니다. HEAD는 [선택한 이름으로 마지막 해시를 조회합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37). Ada가 feature로 [전환해도](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) 기존 커밋 2의 작성자는 Bora이고, [새 커밋에 기록되는 작성자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)는 Ada입니다.

**관련 함수** [Commit · models.py L13–22](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22) [CommitGraph · graph.py L14–16](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16) [Repository.__init__, Repository.init, Repository.head · repository.py L17–37](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L37) [Repository._record · repository.py L54–69](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69)

**용어 풀이**

레코드는 한 대상의 관련 값을 묶은 것입니다. [불변 레코드](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)는 생성 뒤 필드 값의 변경을 막습니다. [인접 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)은 한 정점과 직접 이어진 이웃을 모은 목록이며 여기서는 부모 튜플과 자식 목록을 사용합니다.

**동작 원리.** [`Commit`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)은 해시, 메시지, 작성자, 시각, 부모 튜플을 가진 불변 레코드입니다. [`CommitGraph`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)가 이 레코드와 자식 인접 목록을 소유합니다. [`Repository.branches`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L23)는 브랜치 이름을 끝 해시에 연결하고 `current_branch`는 선택한 이름을 저장합니다. [`head` 속성](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)은 그 이름으로 현재 끝을 읽습니다. [`Repository.author`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)는 다음 커밋에 복사할 작성자명입니다.

**이 분리가 필요한 이유.** SWITCH 한 번은 [선택된 이름만 바꿉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52). 기존 그래프와 작성자를 바꿀 필요가 없습니다. 같은 커밋을 여러 브랜치가 가리켜도 [레코드는 하나](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)입니다.

**추가 설명.** 같은 커밋을 두 브랜치에서 공유하는 동안에도 작성자는 [그 커밋에 저장된 값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)입니다. 예를 들어 Ada가 [feature로 전환](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52)하면 [HEAD가 가리키는 2](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)의 작성자는 Bora이고, 지금 새로 만드는 커밋의 작성자는 Ada입니다. 이전 기록과 현재 사용자 상태를 분리해야 이 차이를 보존할 수 있습니다. [전환 후 상태 · test_mini_git.py L93–112](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112)

<details>
<summary>현재 코드 펼치기 · mini_git/repository.py 17–24행</summary>

```python
def __init__(self) -> None:
    self.graph = CommitGraph()
    self.index = InvertedIndex()
    # branches는 이름 → 마지막 커밋 해시, current_branch는 현재 선택한 이름이다.
    self.branches: dict[str, str | None] = {}
    self.current_branch = "main"
    self.author: str | None = None
    self.next_id = 1
```

</details>

**현재 구현의 실행 결과**

```text
{'main': '00000004', 'feature': '00000002'}
main 00000004 Ada Lee
feature 00000002 Ada Lee Bora Park
```

첫 줄은 [브랜치별 끝 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L23)입니다. 전환 후 세 번째 줄의 Ada Lee는 현재 사용자, Bora Park는 [2를 만들었던 작성자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)입니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
print(r.branches)
print(r.current_branch, r.head, r.author)
r.switch('feature')
print(r.current_branch, r.head, r.author, g.get(r.head).author)
'@ | python -B -
```

</details>

### 2-2. 해시로 어떻게 빠르게 찾고 중복·충돌을 막는가?

> **발표 답변** — [해시를 키로 딕셔너리에서 조회](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)하므로 평균 O(1)에 커밋을 찾습니다. ID는 [1부터 시작하는 번호](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L24)를 [최소 8자리 16진수로 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)한 값입니다. 커밋을 기록할 때 [다음 번호를 1 늘리고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69), 같은 ID를 다시 넣으려 하면 [ValueError로 거부합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L26). 새 저장소에서는 번호가 다시 1부터 시작하므로 ID의 유일성은 한 세션에 한정됩니다.

**관련 함수** [CommitGraph.__init__, CommitGraph.get, CommitGraph.add · graph.py L14–36](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L36) [Repository._record · repository.py L54–69](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69)

**용어 풀이**

딕셔너리는 키 하나로 연결된 값을 찾는 표입니다. 이 과제의 hash는 커밋을 구별하는 [문자열 ID](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)입니다. 딕셔너리는 내부에서 이 문자열을 해시 함수에 넣어 저장 위치를 찾습니다. 두 값의 역할이 다릅니다.

**동작 원리.** [`graph.commits[commit_hash]`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)의 키는 해시 문자열, 값은 커밋 레코드이므로 평균 조회 비용은 O(1)입니다. ID 발급기는 1부터 증가하는 정수를 [최소 8자리 16진수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)로 표현합니다. 같은 세션 안에서 [카운터](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)를 다시 쓰지 않으며 그래프 삽입 단계에서도 [이미 존재하는 키](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)를 검사합니다.

**한계.** 같은 메시지를 두 번 써도 [ID가 다르고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L68), 새 프로세스의 첫 커밋은 [다시 00000001](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L24)입니다. 세션 간 동일한 문자열을 같은 내용의 증거로 사용할 수 없습니다. 중복 ID로 직접 삽입하면 기존 값을 덮어쓰기 전에 [ValueError](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)가 발생합니다.

**추가 설명.** 해시 문자열이 같은 경우와 딕셔너리 내부 해시값이 우연히 같은 경우는 구분합니다. 전자는 [같은 ID의 재등록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)으로 거부합니다. 후자는 딕셔너리가 실제 키의 동등성까지 검사해 구별합니다. [`08x`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)의 8은 최소 표시 폭이어서 8자리를 넘겨도 상위 자릿수를 잘라내지 않습니다.

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 23–36행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
Add login feature
ValueError Duplicate commit: 00000002
4 5
```

같은 레코드를 다시 넣으면 [중복 예외](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)가 발생합니다. 마지막 4와 5는 각각 저장된 커밋 수와 [다음 발급 번호](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)입니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
print(g.get(b).message)
try:
    g.add(g.get(b))
except ValueError as error:
    print(type(error).__name__, error)
print(len(g.commits), r.next_id)
'@ | python -B -
```

</details>

### 2-3. 커밋 추가 시 역색인을 언제, 어떻게 갱신하는가?

> **발표 답변** — 역색인은 단어나 작성자에서 관련 커밋 ID를 찾는 표입니다. 일반 커밋과 병합은 [같은 저장 함수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L86)를 호출합니다. 이 함수는 [그래프 등록 직후 색인을 갱신한 다음 현재 브랜치를 옮깁니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68). `Login login feature`는 [소문자로 바꾸고 중복 단어를 제거해](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22-L27) login과 feature에 한 번씩 등록합니다. [작성자명은 원문 그대로 저장](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L31)하므로 커밋 직후 이름으로 검색할 수 있습니다.

**관련 함수** [Repository._record, Repository.commit, Repository.merge · repository.py L54–86](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L86) [InvertedIndex.add, InvertedIndex.by_author · index.py L20–34](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L34)

**용어 풀이**

역색인(Inverted Index)은 단어에서 그 단어가 나온 기록들로 거슬러 찾아가는 표입니다. 특정 단어에 연결된 ID 모음을 포스팅 목록이라고 합니다. 예컨대 add를 키로 찾으면 2와 3을 얻습니다.

**동작 원리.** `Repository._record`가 레코드를 생성하고 그래프에 추가한 직후 [`index.add(commit)`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L66)을 호출합니다. 이후 [브랜치 끝과 다음 ID](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L67-L68)를 갱신합니다. 일반 커밋과 병합 커밋이 [같은 기록 경로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L86)를 사용하므로 병합 직후에도 작성자와 메시지로 검색할 수 있습니다.

**예시.** 메시지 `Login login feature`는 [소문자 토큰](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22-L27) login과 feature에 각각 같은 커밋 ID 하나를 등록합니다. 별도의 [작성자 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L31)에도 그 ID를 등록합니다. 이렇게 쓰기 시점에 비용을 지불하면 다음 조회에서 [전체 메시지를 읽는 일을 줄입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51).

**추가 설명.** 정렬이나 출력 시점까지 색인을 미루면 막 생성한 커밋이 첫 검색에서 빠질 수 있습니다. 현재는 [`graph.add → index.add → branches 갱신 → next_id 증가`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68) 순서입니다. [후보 제한 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L125-L138)에서는 관련 없는 해시의 원문을 읽으려 하면 즉시 실패하도록 만들어 전체 순회 여부까지 확인합니다. [불필요한 조회 차단 · test_mini_git.py L125–138](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L125-L138)

<details>
<summary>현재 코드 펼치기 · mini_git/repository.py 54–69행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
['00000002', '00000003']
['00000003', '00000004']
['00000004']
```

[첫 줄의 add](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22-L27)는 2·3에, 둘째 줄의 [작성자 Ada Lee](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L31)는 3·4에 연결됩니다. 마지막 줄에서 방금 만든 [병합](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86) 기록도 검색됩니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
print(list(r.index.keywords['add']))
print(list(r.index.by_author('Ada Lee')))
print(list(r.index.by_keyword('merge', g)))
'@ | python -B -
```

</details>

### 2-4. LOG, PATH, ANCESTORS의 탐색을 어떻게 재사용하는가?

> **발표 답변** — 세 명령은 [한 번 저장한 부모·자식 관계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L30-L36)를 공유합니다. 기본 LOG는 [자식의 남은 부모 수를 줄이고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55), ANCESTORS는 [부모만 따라갑니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L72). PATH는 [거리 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)과 [경로 복원](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L113) 양쪽에서 [같은 이웃 함수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)를 호출합니다. [출력 문구는 CLI가 결정](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L129)하므로 테스트에서는 [경로 목록 자체를 비교](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L171-L183)할 수 있습니다.

**관련 함수** [CommitGraph.topological_order, CommitGraph.ancestors, CommitGraph._neighbors · graph.py L38–79](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L79) [CommitGraph.shortest_path · graph.py L90–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L114) [execute · cli.py L106–129](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L106-L129)

**용어 풀이**

메서드는 객체가 가진 데이터를 이용해 작업하는 함수입니다. 반복자(iterator)는 다음 값이 필요할 때 하나씩 꺼내는 객체입니다. 이 구조 덕분에 탐색 결과를 화면에 찍거나 테스트에서 목록으로 모을 수 있습니다.

**동작 원리.** [명령 파서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L62-L79)는 입력과 출력을 맡고, `CommitGraph`는 [`topological_order`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55), [`shortest_path`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L114), [`ancestors`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)로 결과를 돌려줍니다. 같은 부모 튜플과 자식 목록을 읽되 LOG는 [준비된 자식](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)으로 진행하고 ANCESTORS는 [부모만 따릅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70). PATH의 [거리 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)과 [경로 복원](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L113)은 모두 `_neighbors`로 양방향 이웃을 얻습니다.

**테스트 근거.** 그래프 메서드에 테스트 그래프를 직접 주어 CLI 출력 형식에 의존하지 않고 [경로를 비교](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L171-L183)할 수 있습니다. [별도 CLI 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L72)는 사용자가 입력한 명령이 이 메서드까지 연결되는지 확인합니다. [그래프 직접 검사 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184) [CLI 검사 · test_mini_git.py L45–72](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L72)

**추가 설명.** `_neighbors`는 [두 개의 for문](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)으로 부모를 먼저, 그다음 자식을 하나씩 전달합니다. [`yield`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L76-L79)는 호출자가 다음 이웃을 요청할 때 멈춘 자리에서 실행을 이어갑니다. 이웃마다 새 합본 리스트를 만들 필요가 없습니다. LOG와 ANCESTORS에 같은 양방향 이웃 함수를 적용하면 각각 [부모 수 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)과 [조상 범위](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70)가 깨지므로, 공통 그래프 안에서도 간선 방향은 연산별로 선택합니다.

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 74–79행</summary>

```python
def _neighbors(self, commit_hash: str) -> Iterator[str]:
    """PATH에서는 연결을 양쪽으로 걸을 수 있다. 부모 다음에 자식을 하나씩 건넨다."""
    for parent in self.commits[commit_hash].parents:
        yield parent
    for child in self.children[commit_hash]:
        yield child
```

</details>

**현재 구현의 실행 결과**

```text
['00000001', '00000002', '00000003', '00000004']
['00000002', '00000001', '00000003']
['00000003', '00000001', '00000002']
```

한 그래프를 세 번 읽어도 결과가 다릅니다. [전체 로그](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55)는 네 정점, [형제 사이 경로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L114)는 세 정점, [조상](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)은 시작점 4를 뺀 세 정점입니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
print([x.hash for x in g.topological_order()])
print(g.shortest_path(b, c))
print(g.ancestors(d))
'@ | python -B -
```

</details>

### 2-5. docstring과 주석은 어떤 기준으로 작성했는가?

> **발표 답변** — 함수 첫머리의 설명문인 [docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82)에는 호출자가 받을 결과를 적었습니다. 예를 들어 연결된 경로는 해시 목록이고, [연결이 없으면 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L98-L99)입니다. [CLI는 None을 No path로 표시합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122). 코드 안의 주석에는 [거리 표가 방문 기록을 겸한다는 점](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L88-L91)와 [매번 남은 거리를 1씩 줄여야 하는 이유](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L109)를 적었습니다.

**관련 함수** [CommitGraph.ancestors · graph.py L57–60](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L60) [CommitGraph.shortest_path · graph.py L81–99](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L99) [execute · cli.py L116–129](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L129)

**용어 풀이**

[docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82)은 함수나 클래스 첫머리에 두어 호출 방법과 반환 규칙을 설명하는 문자열입니다. [주석](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L109)은 특정 구현 선택의 이유를 읽는 사람에게 전합니다. 예외는 정상 결과를 돌려줄 수 없을 때 호출자에게 보내는 오류 신호입니다.

**동작 원리.** 호출자가 알아야 하는 반환 형태와 경계 조건을 [docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82)에 적었습니다. 예를 들어 `shortest_path(start, target)`은 연결된 경우 해시 목록, [끊긴 경우 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L98-L99)을 반환합니다. `ancestors`는 루트에 대해 [빈 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)을 반환합니다. CLI는 그 값을 각각 [`No path`, `No ancestors`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L129)로 표시합니다.

**주석을 읽는 순서** — [첫 주석](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L88-L91)은 목적지에서 시작한 거리 표가 어떤 값을 기억하는지 설명합니다. [두 번째 주석](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L109)은 경로를 복원할 때 왜 남은 거리를 정확히 1 줄여야 하는지 설명합니다. 거리가 그대로인 이웃을 선택하면 목적지까지 최소 한 번을 더 움직여야 합니다.

**추가 설명.** 주석을 검토할 때는 문서에 적은 동작을 테스트로 구별할 수 있는지 봅니다. 예컨대 [연결이 끊기면 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L98-L99), 같은 시작점과 목적지는 [길이 1인 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L85-L86), 모르는 ID는 [CommandError](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)입니다. 호출부는 이 세 경우를 서로 다른 [사용자 출력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122)으로 변환합니다.

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 81–99행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
None
['00000001']
[]
```

반환값 None, 원소 하나인 목록, 빈 목록이 CLI에서는 각각 [No path](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122), Path: 00000001, [No ancestors](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)로 표시됩니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.branch('island')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
r.switch('island')
e = r.commit('Independent root').hash
print(g.shortest_path(a, e))
print(g.shortest_path(a, a))
print(g.ancestors(a))
'@ | python -B -
```

</details>

<a id="part3"></a>

## 항목 3. 알고리즘 선택의 근거

### 3-1. 커밋 그래프는 왜 DAG여야 하며 순환이 생기면 어떻게 되는가?

> **발표 답변** — DAG는 화살표 방향을 따라 출발점으로 돌아오는 경로가 없는 방향 그래프입니다. [이미 등록된 커밋만 부모로 허용](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)하고 [생성한 커밋의 부모를 고정](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)하므로 부모를 따라갈 때마다 더 먼저 생성된 기록에 도착합니다. [부모가 둘인 병합](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86)도 양쪽 모두 이 조건을 만족합니다. A와 B가 서로의 부모라면 [어느 쪽도 출력 대기열에 들어가지 못해](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55) 기본 로그가 두 커밋을 빠뜨립니다.

**관련 함수** [Commit · models.py L13–22](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22) [CommitGraph.add · graph.py L23–36](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L36) [CommitGraph.topological_order · graph.py L40–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55)

**용어 풀이**

DAG의 D는 방향, A는 순환 없음, G는 정점과 간선의 집합을 뜻합니다. 순환 여부는 한 번 이상 화살표를 따라 출발점으로 되돌아올 수 있는지로 판정합니다. 합쳐지는 두 경로가 있어도 이 조건만 지키면 됩니다.

**동작 원리.** 부모는 커밋을 만들 때 [이미 존재하는 과거 상태](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)입니다. 새 노드에서 부모로 갈 때마다 생성 순서가 줄고 [부모 목록이 고정](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)되므로 시작점으로 돌아올 수 없습니다. [자기 자신을 부모로 지정](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L151-L153)한 새 해시는 기존 부모 조회에 실패합니다.

**왜 생성 시각 대신 생성 순서로 설명하나요?** 같은 시각에 생성된 두 커밋에도 부모와 자식이 있을 수 있습니다. 새 커밋을 넣기 전에 [부모가 이미 등록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)되어야 한다는 조건이 순서를 결정합니다. 순환이 있다고 가정하고 그 안에서 가장 먼저 등록된 커밋을 고르면, 그 커밋조차 순환 안의 다른 커밋을 먼저 등록해야 했다는 모순이 생깁니다.

**반례.** A의 부모가 B이고 B의 부모가 A라면 둘 중 누구도 먼저 출력할 수 없습니다. 손상된 그래프에 현재 Kahn 탐색을 적용하면 두 노드의 [남은 부모 수가 0이 되지 않아](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55) 로그에서 빠집니다. [정상 삽입 경로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)가 이런 관계를 사전에 막습니다. [자기 참조 거부 · test_mini_git.py L152–153](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L152-L153)

**병합하면 원이 생기지 않나요?** 1–2–4–3–1은 도중에 방향을 바꿔야만 걸을 수 있습니다. [부모만 따라가면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70) 4에서 2 또는 3을 거쳐 1에서 멈춥니다. [PATH는 부모와 자식을 모두 이웃으로 보지만](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 커밋에 저장된 부모 관계는 바꾸지 않습니다.

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 23–36행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
CommandError Unknown commit: X
False
```

자기 자신을 부모로 둔 X를 시도합니다. [부모 조회](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L30-L32) 시점에 X가 아직 등록되지 않아 예외가 나고, False로 [삽입](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L151-L153) 전 상태가 유지됨을 확인합니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
from dataclasses import replace
try:
    g.add(replace(g.get(a), hash='X', parents=('X',)))
except ValueError as error:
    print(type(error).__name__, error)
print('X' in g.commits)
'@ | python -B -
```

</details>

<a id="kahn"></a>

### 3-2. LOG의 부모 우선 순서를 어떻게 보장하는가?

> **발표 답변** — 위상 정렬은 모든 부모가 자식보다 먼저 나오도록 순서를 정하는 방법입니다. Kahn 방식에서는 [남은 부모 수가 0인 커밋을 큐에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L41-L46). 큐는 [먼저 넣은 커밋부터 꺼내는 대기열](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50)입니다. 하나를 출력할 때마다 [자식별로 1을 빼고 0이 된 자식만 뒤에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55). 부모가 둘인 4는 2→1→0으로 줄어든 뒤에야 큐에 들어가므로 두 부모보다 먼저 나올 수 없습니다.

**관련 함수** [CommitGraph.add · graph.py L32–36](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L32-L36) [CommitGraph.topological_order · graph.py L38–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55)

**용어 풀이**

위상 정렬은 먼저 처리해야 할 대상과 그 뒤에 처리할 대상의 순서를 지키는 나열입니다. [Kahn(칸) 알고리즘](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55)에서는 선행 조건을 모두 만족한 항목부터 하나씩 꺼냅니다. 예를 들어 2와 3이 모두 끝나야 4를 시작할 수 있다면 2, 3, 4와 3, 2, 4가 모두 유효합니다.

**왜 부모 수를 세나요?** 4는 2와 3의 작업을 합친 기록입니다. 2가 끝났다고 바로 4를 보여 주면 아직 3을 설명하지 못한 상태가 됩니다. 그래서 각 커밋에 “이 커밋을 보여 주려면 먼저 보여 줘야 하는 부모가 몇 개 남았나?”라는 숫자를 붙입니다. 4는 부모가 두 개라서 [남은 수가 2](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L43-L46)로 시작합니다.

**진입 차수(in-degree)**는 어떤 정점으로 들어오는 화살표 수입니다. 커밋에 저장한 화살표는 [자식→부모](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L21-L22)입니다. 로그에서는 ‘먼저 출력할 쪽→기다리는 쪽’으로 읽어야 하므로, 부모→자식인 [`children`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L32-L36)을 사용합니다. 이 방향에서 4로 들어오는 화살표는 2→4와 3→4입니다. 따라서 시작할 때의 [진입 차수는 2](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L43-L44)입니다.

**큐에 누가 들어가나요?** 큐는 먼저 줄을 선 항목이 먼저 나오는 대기열입니다. [`remaining`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L41-L44)은 각 커밋이 아직 기다리는 부모 수입니다. [`ready`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L45-L46)는 그 수가 0이 되어서 지금 꺼내도 되는 커밋을 모아 둔 큐입니다. 표에서는 대괄호 왼쪽이 다음 차례입니다. `—`는 이미 출력해 더 이상 확인할 필요가 없는 칸입니다.

| 방금 한 일 | 1의 남은 수 | 2 | 3 | 4 | 다음 차례 ready | 출력 누적 |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 시작. 부모가 없는 1만 등록 | 0 | 1 | 1 | 2 | [1] | 없음 |
| 1을 출력. 2와 3의 선행 조건 충족 | — | 0 | 0 | 2 | [2, 3] | 1 |
| 2를 출력. 4는 여전히 3을 기다림 | — | — | 0 | 1 | [3] | 1, 2 |
| 3을 출력. 4의 두 조건이 모두 충족됨 | — | — | — | 0 | [4] | 1, 2, 3 |
| 4를 출력. 남은 후보가 없음 | — | — | — | — | [] | 1, 2, 3, 4 |

코드에서 [`popleft()`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50)는 맨 앞 후보를 꺼내고 `yield`는 그 커밋을 호출자에게 하나씩 건넵니다. 이어서 자식마다 1을 빼고 정확히 0이 된 자식만 [`append()`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)로 뒤에 넣습니다. 이 순서를 지키면 부모가 남은 자식은 큐에 들어갈 수 없습니다.

**왜 5가 4보다 먼저 나오는 시연도 있나요?** 아래 실행은 위 예제에 2를 부모로 둔 5와, 4·5를 부모로 둔 [6을 추가](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)합니다. 1을 처리한 뒤 큐는 [2, 3]입니다. 2를 꺼내면 [5는 준비되고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55) 4는 3을 기다리므로 큐가 [3, 5]가 됩니다. [3을 꺼낸 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50)에는 [5, 4]입니다. 결국 1, 2, 3, 5, 4, 6이 나옵니다. [연속 병합 시연 · demo.py L33–36](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)

**왜 O(V + E)인가요?** [큐에서 각 커밋을 한 번씩 꺼내므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50) 정점 V개를 처리합니다. 안쪽 반복문은 [그 커밋의 자식 목록만 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)하므로 전체 반복 횟수를 합하면 간선 E개입니다. [남은 부모 수와 큐](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L41-L46)에는 최대 V개씩 저장합니다. 큐가 비었는데도 남은 정점이 있다면 순환이 있지만, 현재 코드는 별도로 개수를 비교하지 않고 [등록할 때 부모를 확인해 순환을 예방합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32).

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 38–55행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
00000001 ()
00000002 ('00000001',)
00000003 ('00000001',)
00000005 ('00000002',)
00000004 ('00000003', '00000002')
00000006 ('00000004', '00000005')
```

각 줄 왼쪽은 [출력된 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55), 오른쪽은 모든 부모입니다. 4의 부모 3·2와 [6의 부모](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36) 4·5가 각각 자식보다 앞선 줄에 있는지 확인합니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
r.switch('feature')
r.commit('Update login')
r.switch('main')
r.merge('feature')
for x in g.topological_order():
    print(x.hash, x.parents)
'@ | python -B -
```

</details>

<a id="path-bfs"></a>

### 3-3. PATH에서 BFS를 쓰고 연결을 무방향으로 보는 이유는?

> **발표 답변** — BFS는 가까운 정점부터 차례로 방문하는 너비 우선 탐색입니다. 한 번 이동하는 비용이 모두 1이므로 [처음 기록한 거리가 최단 거리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)입니다. 형제 커밋 2에서 3으로 가려면 공통 부모 1까지 올라갔다가 내려와야 하므로 [부모와 자식을 모두 이웃으로 봅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79). [목적지부터 거리를 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L91)한 다음, 출발점에서 [거리가 1 줄어드는 이웃](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L109) 중 [사전순으로 가장 앞선 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113)를 고릅니다.

**관련 함수** [CommitGraph._neighbors, CommitGraph.shortest_path · graph.py L74–97](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L97) [CommitGraph.shortest_path · graph.py L101–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)

**용어 풀이**

BFS(Breadth-First Search, 너비 우선 탐색)는 기준점에서 0번, 1번, 2번 이동해 닿는 정점 순서로 탐색합니다. 무방향 간선은 연결된 두 끝 중 어느 쪽에서든 건널 수 있는 관계입니다.

**동작 원리.** 명세의 거리는 부모 연결을 몇 번 거치는지이며 [모든 간선 비용이 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L96)입니다. [부모와 자식을 모두 이웃으로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 보면 형제 커밋도 공통 부모를 거쳐 이동할 수 있습니다. BFS는 거리별로 정점을 방문하므로 [최초 방문 거리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)가 최단 거리입니다.

**첫 방문이 왜 최단 거리인가요?** [큐의 맨 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)에 새 이웃을 넣으면 거리 1인 정점들이 거리 2인 정점들보다 먼저 처리됩니다. 더 짧은 길이 있었다면 그 길에서 바로 앞 정점이 먼저 처리돼 이미 발견됐어야 합니다. 이 논리는 [모든 이동 비용이 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L96)이라는 가정에 의존합니다.

**동률 처리.** [목적지에서 거리를 구한 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97) 출발점부터 [거리를 1 줄이는 이웃](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L109)만 고릅니다. 이 중 [해시 조각이 가장 작은 쪽](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113)을 택하면 처음 달라지는 자리에서 전체 경로 문자열도 가장 작습니다. 연결 성분 크기에 대해 [시간 O(V+E)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L114), 추가 공간 O(V)입니다.

**추가 설명.** 목적지 4로부터 계산한 [거리 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)는 `{4: 0, 3: 1, 2: 1, 1: 2}`입니다. 3이 먼저 발견되어도 [1에서 복원](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)할 때 거리 1인 이웃 전체를 다시 비교하므로 2를 고릅니다. 매번 거리가 정확히 1씩 줄어드는 것이 최단성의 근거이고, 첫 차이에서 작은 조각을 택하는 것이 [사전순의 근거](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L171-L183)입니다. [사전순 정답 대조 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)

<a id="path-bfs-alternative"></a>

#### 꼬리 질문 · 출발점에서 이웃을 사전순으로 방문하는 BFS도 괜찮지 않나요?

> **제 의견** — 가능합니다. 저는 현재 방식도 목적지와 [연결된 정점을 전부 탐색](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)하고, 경로를 복원할 때 [이웃을 다시 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L113)하므로 정렬을 생략한 이득이 얼마나 클지 궁금했습니다. 이웃이 적거나 이미 사전순으로 정리돼 있고 목적지가 가깝다면, 출발점에서 사전순으로 탐색하다 목적지를 처음 발견할 때 멈추는 편이 더 빠를 수도 있습니다. 현재 방식의 장점은 이웃이 어떤 순서로 저장돼 있어도 정렬 없이 최단 경로와 사전순 조건을 모두 만족한다는 점입니다.

**제안한 방식이 동률을 푸는 원리** — 출발점부터 먼저 들어온 순서대로 큐를 처리하고, 각 정점의 이웃은 사전순으로 큐에 넣습니다. 처음 발견할 때 직전 정점을 기록하고 이후에는 덮어쓰지 않습니다. 같은 거리에서는 앞부분이 사전순으로 작은 경로부터 확장되므로 목적지를 처음 발견한 경로가 동률 중 가장 앞섭니다. 이때 그래프에서 지정한 부모와 탐색 중 기록한 직전 정점은 서로 다를 수 있습니다.

**예시** — `PATH 00000004 00000001`에서 [4의 부모](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86)는 3, 2 순으로 저장돼 있습니다. 두 방법 모두 `4 → 2 → 1`을 고르지만 2를 선택하는 시점이 다릅니다.

| 방식 | 2를 선택하는 과정 | 탐색 종료 시점 |
|---|---|---|
| 제안한 사전순 BFS | 4의 이웃을 2, 3 순으로 큐에 넣고 2에서 1을 처음 발견합니다. | 3을 큐에서 꺼내기 전에 멈출 수 있습니다. |
| 현재 구현 | 목적지 1에서 거리를 기록합니다. 복원할 때 4의 이웃 3과 2 모두 남은 거리가 1이므로 작은 값 2를 고릅니다. | 1에서 도달 가능한 정점을 모두 처리한 뒤 경로를 복원합니다. |

[현재 탐색 범위와 종료 조건 · CommitGraph.shortest_path L90–99](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99) · [복원 시 최솟값 선택 · L101–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)

**비용 비교** — 이웃이 `d`개인 정점에서 매번 비교 정렬을 하면 최악의 경우 `O(d log d)`가 듭니다. 현재 구현은 복원할 때 [이웃을 한 번 훑어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L113) `O(d)`에 다음 정점을 고릅니다. 남은 거리가 매번 [1씩 줄어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L109) 같은 정점을 다시 거치지 않으므로 복원까지 합쳐도 `O(V + E)`입니다. 이웃 목록이 이미 사전순이라면 제안한 BFS도 `O(V + E)`입니다. 현재 코드는 [부모 목록 뒤에 자식 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)을 이어서 읽으므로 전체 이웃의 사전순을 보장하지 않습니다. [이웃을 읽는 순서 · CommitGraph._neighbors L74–79](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)

**PowerShell 시연** — `python demo.py 1-4`를 실행하면 다음 결과를 확인할 수 있습니다. 제안한 방식은 설계 비교용이며 두 방식의 실행 시간을 실측하지 않았습니다.

```text
mini-git> path 00000004 00000001
Path: 00000004 -> 00000002 -> 00000001
```

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 101–114행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
['00000003', '00000002']
['00000001', '00000002', '00000004']
['00000002', '00000001', '00000003']
```

[4의 이웃 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)에는 3이 먼저 나오지만 1→4 경로는 [2를 거칩니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113). 발견 순서와 사전순 동률 처리가 독립적이라는 증거입니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
print(list(g._neighbors(d)))
print(g.shortest_path(a, d))
print(g.shortest_path(b, c))
'@ | python -B -
```

</details>

### 3-4. 직접 구현한 정렬의 평균·최악 복잡도와 안정성은?

> **발표 답변** — 안정 정렬은 비교 기준이 같은 원소의 입력 순서를 유지합니다. 병합 정렬은 [한 단계에서 원소 n개를 처리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L25)하고 [구간 폭을 두 배씩 키우므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L42-L43) 평균과 최악 모두 O(n log n)입니다. [동률이면 왼쪽을 먼저 선택합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37). 삽입 정렬은 [더 큰 값만 오른쪽으로 밀어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L50-L58) 같은 값의 순서를 지킵니다. 평균과 최악은 O(n²)이지만 이미 정렬된 입력에서는 [이동 없이 비교만 하므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58) O(n)입니다.

**실제로 어디에 쓰나요?** [기본 `LOG`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L89-L90)는 부모부터 출력합니다. 날짜순과 작성자순은 [둘 다 병합 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)을 호출합니다. `key`는 비교할 값을 꺼내는 함수입니다. 예를 들어 [`lambda commit: commit.author`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L95)는 커밋에서 작성자 이름만 꺼냅니다. [삽입 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L20-L35)은 `BENCHMARK`에서 병합 정렬과 속도를 비교하고 측정 시간의 중앙값을 구할 때 사용합니다.

**관련 함수** [merge_sort · sorting.py L12–44](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L12-L44) [insertion_sort · sorting.py L47–59](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L47-L59)

**용어 풀이**

안정 정렬은 비교 키가 같은 원소들의 입력 순서를 지킵니다. 최악은 같은 크기의 모든 입력 중 가장 많은 연산이 필요한 경우이고, 평균은 가정한 입력 분포에서의 기대 연산량입니다.

**병합 정렬.** 이미 정렬된 두 줄에서 맨 앞의 값끼리 비교해 [작은 쪽을 결과에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L27-L40). 예를 들어 [1, 4]와 [2, 3]을 합치면 1, 2, 3을 차례로 꺼낸 뒤 남은 4를 붙입니다. 처음에는 [원소 한 개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L25)를 정렬된 구간으로 보고, 한 단계마다 구간 폭을 1, 2, 4 순으로 [두 배씩 키웁니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L42-L43). 단계마다 n개를 처리하고 단계 수가 약 log₂n이므로 [평균·최악 O(n log n)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L12-L44), 추가 공간 O(n)입니다. [동률이면 왼쪽](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) 구간에서 먼저 가져와 입력 순서를 보존합니다.

**삽입 정렬.** 이미 정렬된 앞부분에서 현재 키보다 [큰 값만 한 칸씩](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58) 밀어 넣습니다. 역순 입력은 이동 횟수가 1+2+…+(n−1)이므로 [최악 O(n²)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L50-L58), 일반적인 무작위 입력에서도 평균 O(n²)입니다. [이미 정렬된 입력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L55)은 O(n)입니다. 동률 원소를 밀지 않아 안정적이며 [결과 복사본](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L49)은 O(n)입니다.

**추가 설명.** 동률 원소를 `[(B, 1), (A, 2), (A, 3)]`처럼 구별해 보면 [이름으로 정렬한 결과](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L195-L203)는 `[(A, 2), (A, 3), (B, 1)]`입니다. 병합에서 동률일 때 [오른쪽을 먼저 선택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37)하거나 삽입에서 [같은 값까지 밀면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58) 두 A의 순서가 뒤집힐 수 있습니다. 테스트는 [원본 목록의 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L195-L203)도 다시 확인합니다. [안정성 및 원본 검사 · test_mini_git.py L195–203](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L195-L203)

<details>
<summary>현재 코드 펼치기 · mini_git/sorting.py 12–44행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
merge_sort [('A', 2), ('A', 3), ('B', 1)]
insertion_sort [('A', 2), ('A', 3), ('B', 1)]
original [('B', 1), ('A', 2), ('A', 3)]
```

두 결과에서 A의 번호가 모두 2, 3입니다. 마지막 줄은 두 정렬이 [입력 목록을 보존](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L195-L203)했음을 보여 줍니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
from main import merge_sort, insertion_sort
items = [('B', 1), ('A', 2), ('A', 3)]
for sort in (merge_sort, insertion_sort):
    print(sort.__name__, sort(items, key=lambda x: x[0]))
print('original', items)
'@ | python -B -
```

</details>

### 3-5. 역색인은 순회 검색보다 왜 빠른가?

> **발표 답변** — 역색인은 [커밋을 만들 때 단어별로 관련 ID를 모아 두는 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31)입니다. 1만 건 중 login이 3건에만 있다면 [해당 목록을 찾아 세 해시만 읽습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51). 검색어 길이와 건당 출력 비용이 일정할 때 평균 조회 비용은 O(1), [k건을 꺼내 출력하는 비용](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146)은 O(k)입니다. 대신 [목록을 저장할 공간](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L27)과 [커밋을 쓸 때 갱신하는 비용](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)이 들며, 모두 일치하면 출력만 1만 건입니다.

**관련 함수** [InvertedIndex.add, InvertedIndex.by_author, InvertedIndex.by_keyword · index.py L20–50](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L50) [InvertedIndex.by_keyword · index.py L53–79](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L53-L79)

**용어 풀이**

순회 검색은 각 메시지를 읽어 조건을 검사합니다. 역색인은 커밋을 쓸 때 [단어별로 해시를 모아](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31) 둡니다. 교집합은 여러 목록에 모두 들어 있는 해시만 고르는 연산이며 후보 수를 줄이는 데 씁니다.

**동작 원리.** 순회 검색은 질의마다 전체 메시지의 문자를 읽어 일치 여부를 검사합니다. 역색인은 [토큰](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51) 또는 [작성자명](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34)에서 해시 목록으로 바로 이동합니다. 키 길이와 레코드당 출력량을 상수로 보면 단일 토큰의 평균 비용은 O(1+k)이며 [k는 결과 수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146)입니다.

**한계도 설명하기.** 만 건 중 세 건만 일치하면 [세 건의 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L49-L51)를 읽습니다. 반대로 만 건에 모두 있는 토큰은 [결과 출력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)만 만 건입니다. 여러 단어 질의는 [가장 짧은 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L54-L57)부터 교집합을 구하고 후보 원문에서 [순서와 연속성](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)을 검사하므로 단일 토큰보다 비용이 큽니다.

**여러 단어라면 비용이 얼마나 들까요?** add가 1만 건, login이 3건이면 [세 건부터 검사합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L54-L57). 가장 짧은 목록의 크기가 S이고 서로 다른 검색어가 r개라면 [후보의 포함 여부를 최대 S × r번 확인합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L64-L69). 그중 [공통 후보의 메시지만 다시 읽습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L60-L62). 후보가 `add fast login`이라면 두 단어가 모두 있어도 [연속된 두 칸이 일치하지 않아](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L74-L79) 탈락합니다. 토큰 m개에서 길이 q인 구문을 비교하는 비용은 최악 O(mq)입니다. [후보 밖의 메시지를 읽지 않는지 검사하는 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L125-L138)도 있습니다.

<details>
<summary>현재 코드 펼치기 · mini_git/index.py 36–79행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
add ['00000002', '00000003']
login ['00000002']
feature ['00000002', '00000003']
['00000002']
```

feature는 두 건이고 login은 한 건이므로 마지막 구문 검색에서 [원문을 확인할 후보](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L54-L62)는 2 한 건입니다. [병합](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68) 메시지의 'feature'에는 작은따옴표가 남아 별도 토큰입니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
for word in ('add', 'login', 'feature'):
    print(word, list(r.index.keywords[word]))
print(list(r.index.by_keyword('login feature', g)))
'@ | python -B -
```

</details>

<a id="part4"></a>

## 항목 4. 요구사항이 달라질 때의 설계

### 4-1. 커밋 수가 10배 늘면 어디가 병목이고 어떻게 개선하는가?

> **발표 답변 · 변경 제안** — 커밋당 부모 수와 메시지 길이가 비슷하면 커밋이 10배일 때 [그래프 저장량](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)과 [기본 LOG 처리량](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55)도 대략 10배가 됩니다. PATH는 [목적지에서 도달하는 모든 커밋의 거리를 기록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)하므로 큰 그래프에서는 메모리부터 확인하겠습니다. 먼저 방문 수, 최대 큐 길이, 응답 시간을 측정하겠습니다. 같은 목적지 조회가 잦다면 거리 표를 재사용하고 [병합으로 연결이 바뀔 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86) 폐기하는 방안을 검토하겠습니다.

**현재 코드에서 변경할 부분** [CommitGraph.topological_order · graph.py L38–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55) [CommitGraph.shortest_path · graph.py L90–97](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97) [Repository.log · repository.py L88–95](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

**용어 풀이**

병목은 처리량이나 응답 시간을 제한하는 작업입니다. 캐시는 이전 계산 결과를 저장해 다시 쓰는 공간입니다. 무효화는 데이터가 바뀌어 예전 결과를 더 이상 쓸 수 없을 때 그 결과를 버리는 절차입니다.

**동작 원리.** 커밋당 부모 수와 평균 메시지 길이가 비슷하면 [그래프](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)와 [역색인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L31)의 항목 수도 대략 10배가 됩니다. [전체 LOG](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)는 출력만으로도 전체 커밋 수에 비례합니다. 한 성분 전체를 훑는 PATH에서는 [거리 표와 큐](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)가 커집니다. 날짜·작성자 로그를 반복하면 [매번 전체 병합 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)을 수행합니다. 어느 비용이 지배적인지는 조회 종류, 연결 성분 크기와 결과 건수에 달려 있습니다.

**개선 순서.** 양방향 BFS는 출발점과 목적지에서 각각 가까운 정점부터 찾고 두 탐색이 만나는 경로를 검토하는 방식입니다. 같은 목적지에 PATH가 반복되면 거리 표를 재사용하되 [병합으로 지름길](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86)이 생길 때 무효화해야 합니다. 한 번뿐인 장거리 질의에는 양방향 BFS를 고려하고 동률 후보까지 보존하는지 별도 검증합니다. 읽기가 많은 작성자 로그는 정렬 결과를 캐시하고 [커밋 생성 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68) 만료시킬 수 있습니다. 개선 전후에는 같은 그래프와 질의에서 방문 정점 수, 최대 큐 길이, 응답 시간을 함께 비교합니다.

**추가 설명.** 커밋이 1만 개에서 10만 개로 늘 때 [n log₂n](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L12-L44)의 비율은 약 12.5배, [n²](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L47-L59)은 100배입니다. 이는 입력 분포가 비슷하다는 가정의 연산량 추정입니다. 예를 들어 루트에 자식이 집중된 그래프는 [BFS 큐](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)가 넓어지고, 긴 단일 이력은 큐가 좁아도 거리 표는 전체 길이에 비례합니다. 두 형태를 따로 측정해야 메모리 병목을 구별할 수 있습니다.

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 90–99행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
100 100 99 100
1000 1000 999 1000
```

실측한 네 열은 입력 개수, 정점 수, 간선 수, 경로에 포함된 정점 수입니다. 선형 이력에서 100→1,000개로 늘리면 간선은 99→999개가 됩니다. **예상** — 같은 형태에서 전체 순회량은 약 10배로 증가합니다. 이 예제는 개수를 측정합니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
for size in (100, 1000):
    repo = Repository()
    repo.init('A')
    for i in range(size):
        repo.commit('item')
    graph = repo.graph
    print(size, len(graph.commits), sum(map(len, graph.children.values())), len(graph.shortest_path('00000001', repo.head)))
'@ | python -B -
```

</details>

### 4-2. PATH를 부모 방향으로만 허용하면 결과와 구현은 어떻게 달라지는가?

> **발표 답변 · 변경 제안** — 현재는 [부모와 자식 양쪽으로 이동](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)합니다. 부모만 허용하면 1→4와 형제 사이 2→3은 No path이고 4→1은 4→2→1이 됩니다. [목적지에서 시작하는 거리 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)에서는 실제 이동의 반대로 자식을 따라가겠습니다. [출발점에서 경로를 복원할 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L113)는 부모 중 거리가 1 작은 후보만 남기고 사전순으로 선택하겠습니다.

**현재 코드에서 변경할 부분** [CommitGraph._neighbors, CommitGraph.shortest_path · graph.py L74–97](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L97) [CommitGraph.shortest_path · graph.py L101–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)

**용어 풀이**

도달 가능하다는 말은 허용된 방향으로 목적지까지 가는 길이 있다는 뜻입니다. 역방향 탐색은 목적지에서 시작해 실제 이동을 거꾸로 따라가며 어떤 출발점이 여기에 닿을 수 있는지 찾습니다.

**결과.** 출발점 자신과 그 조상만 도착 가능합니다. 공통 예제에서 1→4와 형제 사이 2→3은 `No path`가 됩니다. 4→1은 두 부모 중 사전순이 앞선 2를 거쳐 4→2→1이고, [4→4](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L85-L86)는 그대로 4 하나입니다.

**구현.** 현재 알고리즘은 [목적지부터 거리를 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)합니다. 이를 유지하려면 역방향 BFS 단계에서는 **[자식 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L32-L36)**을 따라가 목적지에 도달할 수 있는 후손의 거리를 채웁니다. 출발점에서 복원할 때는 **[부모 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L21-L22)** 중 거리가 1 작은 최소 해시를 고릅니다. 두 단계의 이웃을 모두 부모로 바꾸면 목적지가 루트인 경우 첫 BFS가 즉시 끝나 후손의 거리를 잃습니다.

**추가 설명.** 검증할 때는 방향을 뒤집은 쌍을 함께 씁니다. 부모 전용 규칙에서 목적지가 1이면 역방향 BFS가 자식 2와 3, 이어서 4를 발견합니다. 반대로 목적지가 4이면 이 예제에서 4의 자식이 없어 1의 거리가 기록되지 않습니다. [기존 무방향 경로 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L160-L166)의 기준 그래프도 자식에서 부모로만 이동하도록 바꿔야 합니다. [변경 전 대조 기준 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)

<details>
<summary>현재 코드 펼치기 · mini_git/graph.py 74–99행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
00000001 00000004 ['00000001', '00000002', '00000004']
00000004 00000001 ['00000004', '00000002', '00000001']
00000002 00000003 ['00000002', '00000001', '00000003']
00000004 00000004 ['00000004']
```

**부모 방향만 허용할 때의 예상 결과** — 위 네 행을 차례로 읽으면 1→4는 No path, 4→1은 4→2→1, 2→3은 No path, 4→4는 4 하나입니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
for start, end in ((a,d), (d,a), (b,c), (d,d)):
    print(start, end, g.shortest_path(start, end))
'@ | python -B -
```

</details>

### 4-3. 작성자 정렬에도 부모 우선 조건을 추가하면 어떻게 해결하는가?

> **발표 답변 · 변경 제안** — 현재 [전체 커밋을 작성자순으로 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)하면 3이 부모 1보다 앞설 수 있습니다. 부모 우선 조건을 추가한다면 [모든 부모가 출력된 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)만 후보로 두고, [큐에서 꺼내는 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50)를 바꾸겠습니다. 작성자명과 생성 순번을 차례로 비교해 가장 작은 항목을 꺼내는 최소 힙을 쓰겠습니다. 1 다음에는 Ada의 3이 Bora의 2보다 먼저 나오지만, 4는 2까지 기다려야 하므로 결과는 1·3·2·4입니다.

**현재 코드에서 변경할 부분** [CommitGraph.topological_order · graph.py L38–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55) [Repository.log · repository.py L88–95](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

**용어 풀이**

우선순위 큐는 먼저 넣은 시점 대신 정해진 우선순위에 따라 다음 원소를 꺼내는 자료구조입니다. 최소 힙은 가장 작은 키를 맨 위에 유지하는 구현 방법입니다. 여기서는 먼저 부모 조건을 통과한 커밋끼리만 비교합니다.

**동작 원리.** 위상 정렬의 준비 큐에서 [다음 정점을 고르는 규칙](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50)을 바꿉니다. [남은 부모 수가 0](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)인 커밋만 후보에 넣고 그중 작성자명이 가장 앞선 커밋을 꺼냅니다. 작성자가 같을 때 생성 순서를 보존하려면 비교 키를 (작성자명, 생성 순번)으로 둡니다. 수행 효율을 위해 이 키를 비교하는 최소 힙을 직접 구현할 수 있습니다.

**예제로 비교.** [현재 전역 작성자순](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)은 3, 4, 1, 2입니다. 강화된 조건에서는 루트 1을 먼저 출력합니다. 이제 2(Bora)와 3(Ada)가 준비되어 3을 고릅니다. 4는 2의 출력을 기다려야 하므로 최종 순서는 **1, 3, 2, 4**입니다. 부모가 Z이고 자식이 A인 경우에도 부모 우선이므로 작성자 우선순위의 적용 범위는 준비된 정점 사이입니다. 힙 삽입·삭제는 정점마다 한 번이고 간선은 한 번씩 처리해 O(E+V log V)입니다. [현재 두 정렬의 차이 · test_mini_git.py L139–151](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L139-L151)

**추가 설명.** 준비 집합의 변화는 `{1} → {2, 3} → {2} → {4}`입니다. 단순히 위상 정렬 결과를 작성자명으로 다시 [안정 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37)하면 서로 다른 키의 순서는 바뀔 수 있습니다. 예제의 3이 부모 1보다 앞서게 됩니다. 따라서 준비 집합에서 꺼내는 시점에만 작성자 우선순위를 적용해야 합니다.

<details>
<summary>현재 코드 펼치기 · mini_git/repository.py 88–95행</summary>

```python
def log(self, order: str | None = None) -> Iterable[Commit]:
    if order is None:
        return self.graph.topological_order()
    # 옵션이 있는 두 경우 모두 병합 정렬을 사용하고 비교 기준만 바꾼다.
    commits = self.graph.commits.values()
    if order == "date":
        return merge_sort(commits, key=lambda commit: commit.timestamp)
    return merge_sort(commits, key=lambda commit: commit.author)
```

</details>

**현재 구현의 실행 결과**

```text
None [('00000001', 'Alice Kim'), ('00000002', 'Bora Park'), ('00000003', 'Ada Lee'), ('00000004', 'Ada Lee')]
author [('00000003', 'Ada Lee'), ('00000004', 'Ada Lee'), ('00000001', 'Alice Kim'), ('00000002', 'Bora Park')]
```

**부모 우선 조건 추가 시 예상 결과** — 기본 로그 1·2·3·4, 현재 작성자순 3·4·1·2와 달리 준비된 후보만 작성자순으로 고르면 1·3·2·4가 됩니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
r = Repository()
r.init('Alice Kim')
r.commit('Initial commit')
r.branch('feature')
r.switch('feature')
r.init('Bora Park')
r.commit('Add login feature')
r.switch('main')
r.init('Ada Lee')
r.commit('Add payment feature')
r.merge('feature')
g = r.graph
a, b, c, d = g.commits
for order in (None, 'author'):
    print(order, [(x.hash, x.author) for x in r.log(order)])
'@ | python -B -
```

</details>

### 4-4. 카운터와 난수 ID를 교체하면 테스트·재현성·디버깅은 어떻게 변하는가?

> **발표 답변 · 변경 제안** — 현재는 [번호를 순서대로 발급](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L68)하므로 같은 명령을 반복하면 같은 ID가 나옵니다. 난수로 바꾸면 [중복 ID를 거부하는 검사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)에 앞서 충돌한 후보를 다시 뽑아야 합니다. 해시가 바뀌면 [같은 길이의 경로 중 선택되는 길](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)도 달라질 수 있습니다. 테스트에는 A·A·B를 차례로 넣어 두 번째 A 대신 B가 등록되는지 확인하고, 디버깅할 때는 실제 ID와 부모를 함께 기록하겠습니다.

**현재 코드에서 변경할 부분** [Repository.__init__ · repository.py L17–24](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24) [Repository._record · repository.py L54–69](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69) [CommitGraph.add · graph.py L23–31](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L31)

**용어 풀이**

카운터는 매번 일정하게 증가하는 번호입니다. 난수는 생성기로 뽑은 값이고 시드는 그 생성기의 초기 상태를 정하는 입력입니다. 재현성이란 같은 조건으로 다시 실행했을 때 같은 현상을 확인할 수 있는 성질입니다.

**동작 원리.** 카운터는 새 세션에서 같은 순서로 커밋하면 [같은 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L68)가 나오므로 README의 명령을 복사할 수 있고 문제 경로도 재현하기 쉽습니다. 난수는 실행마다 값이 달라질 수 있고 이미 발급한 값과 충돌할 수 있습니다. 등록 전 [기존 키](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)를 확인하고 충돌하면 새 후보를 뽑아야 합니다.

**테스트 설계.** 생성기를 주입해 테스트에서는 [고정 시드](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L164) 또는 정해 둔 후보열을 사용합니다. 예를 들어 후보 A, A, B를 주면 두 번째 커밋은 [A 충돌](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26) 뒤 B로 등록돼야 합니다. 기능 테스트는 반환된 ID로 부모·경로를 검증하고, 동률 경로는 [실제 발급된 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)로 기대 문자열을 계산합니다. 난수 ID를 카운터로 되돌릴 때는 기존 ID와 충돌하지 않도록 다음 카운터를 정해야 합니다. 운영 디버깅에서는 실제 발급 ID와 부모 관계를 함께 기록해야 같은 이력을 복원할 수 있습니다. [고정 시드를 쓴 그래프 테스트 · test_mini_git.py L155–164](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L164)

**추가 설명.** 난수 후보가 계속 충돌하면 재시도 횟수에 상한을 두고 명시적인 실패를 반환하도록 설계할 수 있습니다. 실패 시 그래프 크기, 브랜치 끝, 색인이 호출 전과 같은지 확인합니다. 사전순 동률 테스트에는 생성 순서가 B, A인 두 후보를 넣어 [ID 비교](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)가 생성 순서에 우연히 의존하는지도 검증합니다.

<details>
<summary>현재 코드 펼치기 · mini_git/repository.py 54–69행</summary>

```python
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
```

</details>

**현재 구현의 실행 결과**

```text
A 00000001 00000002
B 00000001 00000002
```

[두 저장소](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L24) 모두 1, 2가 나옵니다. **난수 방식의 예상 결과** — 실행마다 ID와 [사전순 경로 선택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113)이 달라질 수 있습니다. 같은 세션의 두 ID가 다르고 두 번째의 부모가 첫 번째 ID인지 검증하는 방식으로 바꿉니다.

<details>
<summary>PowerShell에서 같은 결과 확인하기 · 블록 전체를 복사해 실행</summary>

```powershell
@'
from main import Repository
for user in ('A', 'B'):
    repo = Repository()
    repo.init(user)
    print(user, repo.commit('same').hash, repo.commit('same').hash)
'@ | python -B -
```

</details>

<a id="part5"></a>

## 항목 5. 보너스 크레딧 확인

> **발표 답변** — [DIFF](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L11-L46)는 두 파일에서 유지·삭제·추가할 줄을 표시합니다. [MERGE](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86)는 두 브랜치의 마지막 커밋을 부모로 기록합니다. [BENCHMARK](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L16-L35)는 같은 입력으로 두 정렬을 다섯 번씩 실행해 중앙값을 비교합니다.

[diff_lines · diff.py L11–46](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L11-L46) [Repository.merge · repository.py L78–86](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86) [benchmark · benchmark.py L11–35](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L11-L35)

**용어 풀이**

- **Diff**는 [두 파일](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L11-L46)에서 무엇을 유지하고 무엇을 삭제·추가하면 되는지 보여 줍니다. **최장 공통 부분 수열(LCS)**은 두 파일에서 순서를 지키며 고를 수 있는 가장 긴 공통 줄 목록입니다. 중간에 다른 줄이 끼어도 됩니다. **동적 계획법**은 작은 구간에서 이미 계산한 값을 표에 저장해 더 큰 문제를 풀 때 재사용하는 방법입니다.
- **병합 커밋**은 두 작업의 끝을 함께 부모로 기록한 새 커밋입니다. 부모 목록의 첫 번째는 [현재 브랜치](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86), 두 번째는 대상 브랜치의 끝입니다.
- **벤치마크**는 같은 조건에서 실행 비용을 재는 실험입니다. **[중앙값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L32-L35)**은 측정값을 작은 순서로 놓았을 때 가운데 값입니다. 5회라면 세 번째 값이므로 한 번 유난히 느린 실행의 영향을 줄일 수 있습니다.

| 보너스 | 시연 | 평가자가 볼 근거 |
| --- | --- | --- |
| Diff | 첫 파일에 keep와 old, 둘째 파일에 keep와 new를 한 줄씩 쓰고 `diff "before file.txt" "after file.txt"` 실행 | [공통 keep](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L31-L46) 앞에 두 칸, 삭제 old 앞에 `- `, 추가 new 앞에 `+ `가 붙습니다. [LCS 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L21-L26)를 따라가며 두 입력의 줄 순서를 지킵니다. |
| Merge | 공통 예제에서 main의 끝이 3이고 feature의 끝이 2일 때 `merge feature` 실행 | [부모 튜플](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86)은 (3, 2), 새 main 끝은 4, feature 끝은 2입니다. 브랜치 포인터와 부모 순서는 [자동 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112)에서도 검사합니다. |
| 정렬 성능 비교 | `benchmark 250 1000 2500` 실행 | 각 크기에서 [같은 난수 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L16-L29)을 두 직접 구현 정렬에 주고 [5회 중앙값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L32-L35)을 ms로 출력합니다. 무작위 입력에서 크기 증가에 따른 두 알고리즘의 증가 폭을 비교합니다. |

실제 수치와 실행 기록은 [보너스 검증](../README.md#보너스-검증)에서 확인할 수 있습니다. 저장소 루트에서 `python -B -m unittest discover -s tests -v`를 실행하면 기본 동작과 경계 사례를 함께 재검증할 수 있습니다.

### 보너스 구현을 코드로 설명하기

#### Diff

> **발표 답변** — DIFF는 [UTF-8 파일 두 개를 줄 단위로 읽고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L49-L55), 순서를 유지하면서 공통으로 남길 수 있는 줄을 최대한 많이 찾습니다. 이를 최장 공통 부분 수열이라고 합니다. [공통 길이를 표에 채운 후](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L21-L26) [그 표를 따라 유지·삭제·추가할 줄을 결정합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L31-L46). keep와 old가 keep와 new로 바뀌면 keep를 유지하고 [길이가 같은 두 선택 중 삭제를 먼저 골라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L36-L41) old를 지운 뒤 new를 추가합니다.

**관련 함수** [diff_lines · diff.py L11–46](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L11-L46) [read_lines · diff.py L49–55](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L49-L55)

```powershell
python .\demo.py diff
```

**실행 결과**

```text
=== diff  보너스 · 두 파일의 줄 비교 ===
[before file.txt]
keep
old

[after file.txt]
keep
new

mini-git> diff "before file.txt" "after file.txt"
  keep
- old
+ new
mini-git> quit
```

대괄호 아래 두 묶음은 [입력 파일](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L61-L65)입니다. diff 명령 아래에서 [공백 두 칸](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L152-L157)으로 시작하는 keep는 공통, - old는 첫 파일에서 삭제, + new는 둘째 파일에 추가된 줄입니다.

[임시 폴더](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L98-L103)에 [파일 두 개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L61-L65)를 만들고 원문과 실제 비교 결과를 표시합니다. 시연이 끝나면 임시 폴더를 정리합니다. [파일 준비와 실행 · demo.py L58–76](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L58-L76) [임시 폴더 수명 · demo.py L91–101](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L91-L101)

[표의 각 칸](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L21-L26)에는 두 위치에서 시작하는 공통 부분 수열의 최대 길이를 저장합니다. 줄이 다르면 한쪽을 건너뛴 두 칸을 비교하고 [동률이면 삭제](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L36-L41)를 먼저 출력합니다. 공통 길이가 L이면 삭제 m−L개와 추가 n−L개가 필요합니다. 테스트는 결과에서 추가 줄을 빼면 첫 입력이, 삭제 줄을 빼면 둘째 입력이 [복원되는지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L204-L222)도 확인합니다. [최소 편집 수 검사 · test_mini_git.py L204–222](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L204-L222)

#### Merge

> **발표 답변** — MERGE는 [현재 브랜치와 상대 브랜치의 끝을 순서대로 부모로 기록합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86). main이 3, feature가 2라면 병합 커밋 4의 부모는 3과 2입니다. [main만 4로 옮기므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68) [feature에서 다음 커밋 5를 만들면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L50-L53) 조상은 2와 1입니다. [한쪽이 비었거나 두 끝이 같으면 거부](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L82-L85)하고, 서로 다른 두 끝이면 한쪽이 조상이어도 [병합 기록을 만듭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86).

**관련 함수** [Repository.merge · repository.py L78–86](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86) [Repository._record · repository.py L54–69](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69)

```powershell
python .\demo.py merge
```

**실행 결과 발췌**

```text
mini-git> merge feature
[main 00000004] Merge branch 'feature'
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002
mini-git> switch feature
Switched to branch: feature
mini-git> commit "Continue feature"
[feature 00000005] Continue feature
mini-git> ancestors 00000005
Ancestors: 00000002, 00000001
mini-git> quit
```

4를 만든 뒤 feature로 돌아가 [5를 새로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L50-L53) 만들었습니다. 5의 조상이 2, 1뿐이므로 병합 당시 [feature의 끝](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)은 2였음을 확인할 수 있습니다. 이 시연의 5는 1-4에서 만든 독립 루트와 다른 세션의 커밋입니다.

<details>
<summary>저장소 준비부터 종료까지 전체 출력 보기</summary>

```text
=== merge  보너스 · 두 부모와 브랜치 포인터 ===
mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim
mini-git> branch island
Created branch: island
mini-git> commit "Initial commit"
[main 00000001] Initial commit
mini-git> branch feature
Created branch: feature
mini-git> switch feature
Switched to branch: feature
mini-git> init "Bora Park"
Updated current user.
Current branch: feature
Current user: Bora Park
mini-git> commit "Add login feature"
[feature 00000002] Add login feature
mini-git> switch main
Switched to branch: main
mini-git> init "Ada Lee"
Updated current user.
Current branch: main
Current user: Ada Lee
mini-git> commit "Add payment feature"
[main 00000003] Add payment feature
mini-git> merge feature
[main 00000004] Merge branch 'feature'
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002
mini-git> switch feature
Switched to branch: feature
mini-git> commit "Continue feature"
[feature 00000005] Continue feature
mini-git> ancestors 00000005
Ancestors: 00000002, 00000001
mini-git> quit
```

</details>

병합 후 feature에서 [새 커밋 5](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L50-L53)를 만듭니다. [조상](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)은 2와 1입니다. 이 시연에서는 5가 feature의 후속 커밋입니다.

부모 순서는 [현재 끝, 대상 끝](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86)입니다. 두 끝이 같거나 하나라도 비어 있으면 [기록 전에 오류](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L82-L85)를 반환합니다. 서로 다른 두 끝이면 한쪽이 다른 쪽의 조상이어도 [병합 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86)을 만듭니다. 테스트는 [부모 튜플](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112)과 양쪽 브랜치 포인터를 직접 확인합니다. [포인터 검증 · test_mini_git.py L93–112](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112)

#### Benchmark

> **발표 답변** — BENCHMARK의 [기본 크기는 250개, 1,000개, 2,500개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L168-L170)입니다. [난수 시작값을 42로 고정](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L11-L19)하고 [두 정렬에 같은 목록을 주어 각각 다섯 번 측정하고 결과가 일치하는지 검사합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L20-L29). [시간을 정렬한 뒤 세 번째 값인 중앙값을 밀리초로 표시합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L31-L35). 한 번의 유난히 느린 실행에 덜 흔들리도록 중앙값을 사용하며, 평가할 때는 입력 크기에 따른 증가 폭을 비교합니다.

**관련 함수** [benchmark · benchmark.py L11–35](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L11-L35) [execute · cli.py L158–170](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L158-L170)

```powershell
python .\demo.py benchmark
```

**실행 결과**

```text
=== benchmark  보너스 · 정렬 시간 비교 ===
mini-git> benchmark 250 1000 2500
Median of 5 runs per sort (ms)
     Size     Merge sort   Insertion sort
      250          0.347            1.333
     1000          1.479           22.938
     2500          4.298          136.884
mini-git> quit
```

각 열은 5회 측정의 [중앙값(ms)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L32-L35)입니다. 이 실행에서 입력이 250개에서 2,500개로 10배 늘 때 병합 정렬은 약 12.4배, 삽입 정렬은 약 102.7배 걸렸습니다. 재실행할 때는 수치 자체보다 같은 입력에서 두 열의 증가 폭을 비교하세요.

시간은 실행할 때마다 달라집니다. 크기별로 두 정렬의 중앙값을 비교하세요.

입력 생성과 결과 비교는 [측정 구간 밖](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L16-L29)에서 수행합니다. 두 정렬 함수의 [원본 복사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L14-L15) 시간은 포함됩니다. 측정값 다섯 개를 직접 구현한 삽입 정렬로 정렬해 [가운데 값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L32-L35)을 사용합니다. 실행 시간이 매번 달라지므로 테스트에서는 특정 밀리초 값 대신 [요청한 크기](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L223-L240)와 결과 형식을 검사합니다. [출력 검사 · test_mini_git.py L223–240](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L223-L240)

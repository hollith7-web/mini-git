# Mini Git 동료평가 문항별 상세 답변

[명령어 모음](#commands) · [23개 문항 목차](#questions) · [2-1 커밋과 HEAD부터 읽기](#q2-1) · [알고리즘](#q3-1) · [설계 변경](#q4-1) · [보너스](#q5-1)

## 동료평가 시작하기

### 발표자 PC에서 바로 실행하기

**프로젝트 폴더 주소**

```text
C:\Users\Adohi\Documents\Codex\2026-12-08\new-chat\outputs
```

PowerShell을 열고 아래 두 줄을 그대로 붙여넣으면 위 폴더로 이동해 전체 시연을 시작합니다. **Enter**로 다음 문항에 넘어가고, **q → Enter**로 종료합니다.

```powershell
Set-Location -LiteralPath 'C:\Users\Adohi\Documents\Codex\2026-12-08\new-chat\outputs'
python demo.py review --step
```

다른 PC에서는 아래 1단계에서 저장소를 받은 폴더를 사용하세요.

**추천 진행 순서**는 PowerShell에서 `python demo.py review --step`으로 문항 23개를 순서대로 확인하고, 평가자가 요청한 입력은 `python main.py`에서 직접 실행한 뒤, 마지막에 자동 테스트 결과를 확인하는 것입니다. 화면 왼쪽에는 이 답변서를, 오른쪽에는 PowerShell을 열어 두면 문항과 출력을 함께 볼 수 있습니다.

<a id="commands"></a>

### 명령어 모음

**PowerShell에서 실행** · `PS ...>`가 보일 때 아래 명령 중 필요한 한 줄을 입력합니다. `mini-git>`가 보이면 `QUIT`으로 종료한 뒤 실행합니다.

| 명령 | 용도 |
|---|---|
| `python main.py` | 새 세션을 열고 직접 명령 입력 |
| `python demo.py review --step` | 23문항을 한 문항씩 진행. Enter로 다음 문항, q로 종료 |
| `python demo.py review` | 23문항을 쉬지 않고 실행 |
| `python demo.py 4-1 --explain` | 병목 측정 한 문항만 실행. 번호를 1-1~5-3 중 원하는 [문항 번호](#questions)로 교체 |
| `python demo.py` | 기능 6개와 보너스 3개의 CLI 입출력 실행 |
| `python demo.py 1-6 --raw` | 검색과 정렬의 전체 CLI 입출력 확인. 번호를 빼면 9개 원본 시연 실행 |
| `python -B -m unittest discover -s tests -v` | 자동 테스트 18개 실행 |

**Mini Git 안에서 실행** · `python main.py`로 시작해 `mini-git>`가 보이면 입력합니다. 아래는 명령별 예시입니다. 분기와 병합을 순서대로 실행하려면 [전체 입력 예제](../README.md#재현-예제)를 사용하세요.

| 입력 예시 | 실행 결과 또는 조건 |
|---|---|
| [`INIT "Alice Kim"`](#q1-1) | 첫 호출은 빈 main과 사용자를 설정합니다. 다시 호출하면 이후 작성자만 바뀝니다. |
| [`COMMIT "Initial commit"`](#q1-2) | 현재 브랜치에 커밋을 추가합니다. 첫 커밋에는 부모가 없습니다. |
| [`BRANCH feature`](#q1-2) | 현재 끝을 가리키는 feature를 만듭니다. 선택한 브랜치는 유지합니다. |
| [`SWITCH feature`](#q1-2) | 다음 커밋을 기록할 브랜치를 feature로 바꿉니다. |
| [`MERGE feature`](#q5-2) | main에서 실행하면 main과 feature의 끝을 부모로 새 커밋을 만듭니다. 두 끝이 서로 달라야 하고 비어 있으면 안 됩니다. |
| [`LOG`](#q1-3) | 전체 이력을 부모가 자식보다 먼저 나오도록 출력합니다. |
| [`LOG --sort-by=date`](#q1-6) | 전체 이력을 UTC 생성 시각 오름차순으로 출력합니다. |
| [`LOG --sort-by=author`](#q1-6) | 전체 이력을 작성자 이름 오름차순으로 정렬합니다. 이름이 같으면 등록 순서를 유지합니다. |
| [`SEARCH login`](#q3-5) | 메시지에서 단어 login을 찾습니다. 대소문자는 구분하지 않습니다. |
| [`SEARCH "login feature"`](#q3-5) | 두 단어가 이 순서대로 붙어 있는 메시지만 찾습니다. |
| [`SEARCH --author="Ada Lee"`](#q1-6) | 작성자 전체 이름이 대소문자까지 정확히 일치하는 커밋만 출력합니다. |
| [`PATH 00000002 00000003`](#q1-4) | 부모와 자식 양쪽으로 이동해 가장 짧은 경로를 찾습니다. |
| [`ANCESTORS 00000004`](#q1-5) | 4에서 부모만 따라가며 모든 조상을 한 번씩 출력합니다. 4 자신은 제외합니다. |
| [`DIFF "before file.txt" "after file.txt"`](#q5-1) | 실제로 존재하는 UTF-8 파일 두 개를 비교합니다. 예제 파일은 `python demo.py diff`로 자동 준비해 시연할 수 있습니다. |
| [`BENCHMARK`](#q5-3) | 기본 250·1,000·2,500개로 두 정렬을 비교합니다. `BENCHMARK 100 500`처럼 크기를 지정할 수도 있습니다. |
| `EXIT` 또는 `QUIT` | 세션을 종료합니다. 메모리에 보관한 커밋은 사라집니다. |

**언제 위상 정렬을 쓰고 언제 값을 비교하나요?**

| 명령 | 실제 호출과 기준 |
|---|---|
| [`LOG`](../mini_git/repository.py#L88-L90) | [Kahn 위상 정렬](../mini_git/graph.py#L38-L55)로 모든 부모가 먼저 나온 커밋부터 출력합니다. |
| [`LOG --sort-by=date`](../mini_git/repository.py#L92-L94) | 병합 정렬로 저장된 UTC 시각이 이른 순서대로 출력합니다. |
| [`LOG --sort-by=author`](../mini_git/repository.py#L92-L95) | 병합 정렬로 전체 작성자명을 오름차순 비교합니다. |
| [`BENCHMARK`](../mini_git/benchmark.py#L11-L35) | 병합 정렬과 삽입 정렬의 시간을 비교하고 삽입 정렬로 측정값의 중앙값을 구합니다. |

**이미 순서대로 등록하는데 왜 날짜순으로 정렬하나요?** 두 순서가 같을 때가 많지만 등록 순서가 시각 순서를 보장하지는 않습니다. [현재 시각을 읽어 저장](../mini_git/repository.py#L54-L69)하므로 시스템 시계가 뒤로 조정될 수도 있습니다. [단위 테스트](../tests/test_mini_git.py#L139-L150)에서는 01·02·03·04에 기준 시각으로부터 각각 5초·10초·1초·10초를 지정합니다. 날짜순은 **03 → 01 → 02 → 04**입니다. 같은 10초인 02와 04는 [안정 정렬](#q3-4) 덕분에 등록 순서를 유지합니다. 두 정렬 옵션은 기본 LOG의 위상 정렬을 거치지 않습니다.

**작성자 검색과 정렬은 어떻게 다른가요?** [1-6 예제](#q1-6)에서 `SEARCH --author="Ada Lee"`는 Ada의 3·4 두 건만 남깁니다. `LOG --sort-by=author`는 Ada Lee → Alice Kim → Bora Park 순으로 3·4·1·2 네 건을 모두 출력합니다. [작성자 조회](../mini_git/index.py#L33-L34) · [정렬 키 선택](../mini_git/repository.py#L88-L95) · [정렬별 안정성·시간·공간 비교표](#sorting-guide)

[명령 이름만 대문자로 변환](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L66-L70)하므로 `LoG --sort-by=author`는 실행되지만 [`LOG --sort-by=AUTHOR`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L106-L114)와 [`SEARCH --AUTHOR=Ada`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L131-L143)는 `Invalid args`입니다. [브랜치 이름](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L39-L52)도 구분하므로 `BRANCH Feature`로 만들었다면 `switch Feature`로 전환합니다. 옵션은 표에 적힌 소문자 그대로 입력하고 공백을 포함하는 값은 따옴표로 묶으세요. PATH와 ANCESTORS에는 현재 세션에서 발급된 전체 해시를 씁니다. [명령과 인자 개수](../mini_git/cli.py#L14-L31)

### 1. 실행할 폴더에서 PowerShell 열기

**이미 파일을 받았다면** Windows 파일 탐색기에서 `main.py`, `mini_git`과 `review` 폴더, `demo.py`, `README.md`, `docs`, `tests`가 함께 보이는 폴더를 엽니다. 탐색기 주소 표시줄에 `powershell`을 입력하고 Enter를 누르면 그 폴더에서 PowerShell이 열립니다. 이 문서가 들어 있는 `docs` 폴더를 열었다면 한 단계 위로 올라가세요.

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
python demo.py review --step
```

각 문항은 **문항 제목 → mini-git> 입력 → 실제 응답** 순서로 읽습니다. 1-1의 첫 `Repository not initialized`는 초기화 전 동작입니다. Enter로 다음 문항에 넘어가고 q를 입력하면 종료합니다. 특정 문항만 보려면 `python demo.py 2-1`처럼 번호를 지정합니다.

- **기본 실행**은 모든 문항에서 `main.py`를 실행합니다. 해시, 메시지, 시각, 오류를 그대로 표시하고 명령 사이를 한 줄 띄웁니다. `python demo.py 2-3`으로 검색부터 확인할 수 있습니다.
- **해설**은 `python demo.py 2-3 --explain`처럼 실행합니다. 별도 예제로 내부 상태를 확인합니다. 4-1의 100개·1,000개 측정과 4-3의 제안 코드도 이 모드에서 실행합니다.
- **연속 출력**은 `python demo.py 1-4 --raw`처럼 실행합니다. 명령 사이의 빈 줄을 생략합니다.

| 보여 줄 내용 | PowerShell에서 따로 실행할 명령 |
| --- | --- |
| 23개 전체를 연속 실행 | `python demo.py review` |
| 구조, 알고리즘, 설계 변경 중 한 문항 | `python demo.py 2-1`, `python demo.py 3-2`, `python demo.py 4-2` |
| CLI 9개 전체 입력과 응답 | `python demo.py --raw` |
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

마지막에 `Ran 18 tests`와 `OK`가 표시되면 18개 테스트가 모두 통과한 것입니다. `Unknown command: PYTHON`이 뜨면 `mini-git>`에서 `quit`으로 나온 뒤 다시 실행하세요. `can't open file`이 뜨면 1단계의 파일 목록을 확인하세요.

처음 코드를 읽는다면 [명령 한 줄을 따라가는 연습](../README.md#first-read)에서 시작하세요. `COMMIT "B"`를 입력한 뒤 브랜치, 그래프, 검색 결과가 어떻게 달라지는지 단계별로 확인할 수 있습니다.

<a id="questions"></a>

## 문항 바로 가기

[전체 데모 코드](../demo.py) · [CLI 결과를 요약하는 부분](../review/display.py) · [저장소와 알고리즘을 직접 확인하는 부분](../review/questions.py)

시연을 건너뛰고 구두 평가를 준비할 때는 **2-1**부터 읽습니다. 코드가 필요한 문장에는 해당 파일의 행 링크를 연결했습니다. 접힌 코드는 인용문 아래에서 선택해 볼 수 있습니다.

| 항목 | 문항 |
|---|---|
| 기능 | [1-1 초기화와 빈 브랜치](#q1-1) · [1-2 분기와 전환](#q1-2) · [1-3 부모 우선 로그](#q1-3) · [1-4 경로와 예외](#q1-4) · [1-5 조상과 중복](#q1-5) · [1-6 검색과 정렬](#q1-6) |
| 구조 | [2-1 커밋·HEAD·사용자](#q2-1) · [2-2 ID와 충돌](#q2-2) · [2-3 역색인 갱신](#q2-3) · [2-4 그래프 재사용](#q2-4) · [2-5 주석과 반환값](#q2-5) |
| 알고리즘 | [3-1 DAG와 순환](#q3-1) · [3-2 Kahn 위상 정렬](#q3-2) · [3-3 BFS와 사전순](#q3-3) · [3-4 정렬과 안정성](#q3-4) · [3-5 검색 비용](#q3-5) |
| 설계 변경 | [4-1 규모가 10배라면](#q4-1) · [4-2 부모 방향만 허용](#q4-2) · [4-3 부모 우선과 작성자순](#q4-3) · [4-4 난수 ID로 변경](#q4-4) |
| 보너스 | [5-1 DIFF](#q5-1) · [5-2 MERGE](#q5-2) · [5-3 BENCHMARK](#q5-3) |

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

각 문항의 **발표 답변**을 먼저 읽으세요. 첫 인용문에 결론과 근거를 모았습니다. 이어지는 **코드로 확인하기**에서 각 설명 아래의 코드 블록을 펼치면 실제 구문과 원본 링크가 나옵니다. 문장 안에서 밑줄 친 동작이나 조건을 누르면 GitHub에서 그 부분의 코드가 강조됩니다. 예를 들어 PATH에서 [거리를 계산하는 부분](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)과 [동률을 처리하는 부분](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)은 서로 다른 줄에 있습니다.

| 구분 | 평가 중 확인하는 방법 |
| --- | --- |
| 프로그램이 자동 처리하는 일 | 시연 파일이 입력을 보내고 Mini Git이 커밋 ID 발급, 탐색, 검색과 정렬을 수행합니다. 자동 테스트는 지정한 기대 결과와 실제 반환값을 비교합니다. |
| 사람이 확인하는 일 | 시연에서는 출력된 해시와 부모 관계를 대조하고, 같은 거리의 두 경로 중 선택된 이유를 설명합니다. 성능은 입력 크기별 변화 추세를 읽습니다. 시연 중 명령이 끝났다는 사실만으로 채점이 끝나지는 않습니다. |
| 항목 4의 설계 제안 | 현재 실행 화면을 먼저 확인한 뒤, 가정을 바꿨을 때 예상되는 값과 바꿀 코드를 설명합니다. 링크는 현행 동작의 근거입니다. |

**실행 기록 읽는 법** — 각 문항의 첫 데모 화면은 2026년 12월 17일 실행 결과입니다. 뒤에 나오는 CLI 원문과 함수별 대조 기록은 12월 16일의 예시입니다. 커밋 시각은 UTC로 표시되고 정렬 측정값은 실행마다 달라집니다. 각 문항은 실제 CLI 기록을 먼저 보여 줍니다. 긴 준비 과정과 기존 해설은 따로 펼칠 수 있습니다. 각 명령은 저장소 루트에서 독립적으로 실행할 수 있습니다. 항목 4의 가정에 따른 변화는 예상 결과로 표시했습니다.

구현 설명 중에는 저장소와 색인에 `1-2`와 `1-6`, 위상 정렬에 `1-3`, BFS에 `1-4`, 조상 탐색에 `1-5`를 다시 실행하면 됩니다. 4-3은 평가용 코드의 실제 결과를, 4-2와 4-4는 변경 후 예상 결과를 구분해 표시합니다.

평가표의 10~11쪽 순서에 맞춰 질문의 요지를 옮겼습니다. 항목 1~4는 각각 6·5·5·4문항이고, 항목 5는 보너스 크레딧입니다. 답변의 숫자 1~5는 CLI 해시에서 앞의 0을 뺀 값입니다. 명령에는 전체 해시를 입력합니다. 실습은 [README의 복사용 명령과 전체 출력](../README.md#재현-예제)을 사용합니다.

**공통 사례.** [Alice가 1을 만들고 Bora와 Ada가 각각 2와 3을 만듭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L12-L21). 2와 3은 모두 1에서 출발합니다. [main에서 feature를 병합](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L22-L23)하면 4의 [부모 순서는 3, 2](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L80-L86)입니다. [첫 커밋 전에 만든 island](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L12)에서 새로 커밋하면 [부모 없는 루트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)가 생깁니다. 단, [연속 병합 시연](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)의 5는 feature에서 2에 이어 만든 커밋입니다.

코드 블록은 접어 두었습니다. 문맥을 더 보려면 **현재 코드 펼치기**에서 더 긴 범위를 확인하세요. 항목 4의 링크는 변경을 검토할 현행 코드에 연결됩니다. 4-3은 제안 코드를 데모에서 별도로 실행합니다. 기본 프로그램의 동작은 유지합니다.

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

<a id="q1-1"></a>

### 1-1. INIT 후 main, HEAD, 작성자가 올바르게 설정되는가?

> **발표 답변** — [첫 INIT은 main을 만들고 입력한 이름을 현재 사용자로 저장합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32). 선택된 브랜치는 main이지만 가리키는 커밋이 없어 [head는 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다. 그래서 [LOG는 No commits](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)이고 [첫 커밋은 부모가 없습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76). 같은 세션에서 INIT을 다시 호출하면 다음 작성자만 바뀌고, 기존 브랜치와 과거 커밋은 유지됩니다.

**코드로 확인하기**

첫 INIT에서 [작성자가 아직 None이면 main을 만들고 작성자를 저장합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32). main이 있다는 것과 커밋이 있다는 것은 다릅니다. 이때 [main의 끝은 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다.

<details>
<summary>코드 보기 · 첫 초기화와 사용자 변경을 구분하는 조건 · repository.py 26–32행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32)

```python
def init(self, author: str) -> bool:
    """최초 INIT에서만 빈 main을 만든다. 이후 INIT은 작성자만 바꾼다."""
    first_init = self.author is None
    if first_init:
        self.branches["main"] = None
    self.author = author
    return first_init
```

</details>

초기화 전에는 [저장소 명령을 거부](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L78-L79)하지만 초기화 후에는 LOG를 실행할 수 있습니다. 아직 출력할 기록이 없어서 [No commits](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)가 나옵니다.

<details>
<summary>코드 보기 · 초기화 전 명령을 거부하는 조건 · cli.py 78–79행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L78-L79)

```python
if command not in STANDALONE_COMMANDS and repo.author is None:
    raise CommandError("Repository not initialized")
```

</details>

[현재 끝이 None이면 부모 자리에 빈 튜플을 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76). 이후 INIT은 [브랜치를 다시 만들지 않고 작성자만 바꾸므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32) 첫 커밋에는 Alice가 남고 다음 커밋에는 새 이름이 기록됩니다.

<details>
<summary>코드 보기 · 첫 커밋에 부모가 없는 이유 · repository.py 71–76행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)

```python
def commit(self, message: str) -> Commit:
    head = self.head
    if head is None:
        return self._record(message, ())
    # 원소가 하나인 튜플에는 쉼표가 필요하다.
    return self._record(message, (head,))
```

</details>

**1-1 데모 실행과 실제 화면**

```powershell
python demo.py 1-1
```

```text
=== 1-1  초기화와 첫 커밋 ===

mini-git> log
Repository not initialized

mini-git> init "Alice Kim"
Initialized repository.
Current branch: main
Current user: Alice Kim

mini-git> log
No commits

mini-git> commit "Initial commit"
[main 00000001] Initial commit

mini-git> log
commit 00000001 (Alice Kim, 2026-12-17 12:30:15.392959+00:00)
Initial commit

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 1-1 --explain
```

```text
=== 1-1  초기화와 첫 커밋 ===
  질문  INIT 전과 첫 커밋 전의 LOG가 어떻게 다른가?
  log  →  Repository not initialized
  초기화 직후   main=없음  |  HEAD=main(없음)  |  사용자=Alice Kim
  log  →  No commits
  commit "Initial commit"  →  [main 00000001] Initial commit  |  부모=()
  log  →  commit 00000001 (Alice Kim, 2026-12-17 11:00:44.339784+00:00)
  추가 확인  INIT Bob 후 사용자=Bob, 첫 작성자=Alice Kim
  확인  초기화 전에는 명령 거부, 초기화 후에는 빈 로그입니다.
```

</details>

**용어 풀이**

세션은 프로그램을 시작해 종료할 때까지의 한 번의 실행입니다. 초기화는 이 세션에 [첫 브랜치와 사용자를 준비하는 작업](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32)입니다. [None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L30)은 브랜치가 아직 가리킬 커밋이 없다는 값입니다.

**예제에 적용하기** — 새 세션에서 `init "Alice Kim"`을 실행하면 [`Current branch: main`, `Current user: Alice Kim`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L85-L92)이 표시됩니다. 내부 상태는 [`current_branch == "main"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L23), [`branches["main"] is None`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32)입니다. 브랜치는 이미 선택돼 있고 첫 커밋을 기다리는 상태입니다. 이때 `log`는 [`No commits`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)입니다.

**후속 확인.** [첫 커밋의 부모 튜플](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L72-L76)은 비어 있고 작성자는 Alice Kim입니다. 이후 `init "Ada Lee"`를 실행하면 [다음 커밋부터 작성자가 바뀝니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32). 기존 커밋의 작성자는 [생성 당시 값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)으로 유지됩니다.

**더 살펴볼 점** — 초기화 전후에 같은 LOG를 실행해 보세요. 처음에는 [`Repository not initialized`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L78-L79), 초기화 직후에는 [`No commits`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)가 나옵니다. 첫 상태는 저장소 명령을 실행할 수 없고, 둘째 상태는 유효한 저장소에 기록이 0건인 상태입니다. [`init`의 반환값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L28-L32)은 첫 호출이면 True, 재호출이면 False여서 CLI가 [초기화와 작성자 변경을 구분합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L85-L92). [오류 복구 검사 · test_mini_git.py L74–92](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L74-L92)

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
python .\demo.py 1-1 --raw
```

**CLI 원본 실행 결과**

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

<a id="q1-2"></a>

### 1-2. BRANCH, SWITCH 후 COMMIT은 선택한 브랜치에 반영되는가?

> **발표 답변** — [BRANCH는 현재 커밋의 해시를 새 이름에 복사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)하고, [SWITCH는 다음에 쓸 브랜치를 선택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52)합니다. 두 명령 모두 커밋을 만들지 않습니다. [COMMIT만 선택한 브랜치의 끝을 부모로 삼아 새 기록을 만들고 그 브랜치만 이동시킵니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L76). 1에서 분기해 feature에 2를 만들어도 main은 1이므로, main에서 만든 3의 부모도 1입니다.

**코드로 확인하기**

[BRANCH는 새 이름에 현재 끝의 해시만 복사합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48). 1에서 feature를 만들면 main과 feature가 같은 1을 가리키며, 새 커밋은 생기지 않습니다.

<details>
<summary>코드 보기 · 브랜치 생성 시 복사하는 값 · repository.py 44–48행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)

```python
def branch(self, name: str) -> None:
    """현재 끝의 해시만 복사한다. 새 브랜치로 이동하려면 SWITCH를 쓴다."""
    if name in self.branches:
        raise CommandError(f"Branch already exists: {name}")
    self.branches[name] = self.head
```

</details>

[SWITCH는 브랜치가 존재하는지 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L39-L42)한 뒤 [현재 이름을 바꿉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52). 잘못된 이름이면 대입 전에 멈추므로 기존 선택이 유지됩니다.

<details>
<summary>코드 보기 · 전환 전에 이름부터 확인하는 이유 · repository.py 50–52행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52)

```python
def switch(self, name: str) -> None:
    self._branch_tip(name)
    self.current_branch = name
```

</details>

[COMMIT은 선택한 브랜치의 끝을 부모로 삼고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76) [그 이름에만 새 해시를 대입합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69). 그래서 feature에서 만든 2와 main에서 만든 3의 부모는 모두 1이고 두 브랜치의 끝은 각각 2와 3입니다.

<details>
<summary>코드 보기 · 현재 브랜치 하나만 이동하는 대입문 · repository.py 65–69행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)

```python
self.graph.add(commit)
self.index.add(commit)
self.branches[self.current_branch] = commit.hash
self.next_id += 1
return commit
```

</details>

**1-2 데모 실행과 실제 화면**

```powershell
python demo.py 1-2
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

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
```

</details>

```text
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

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 1-2 --explain
```

```text
=== 1-2  브랜치 전환과 분기 ===
  질문  어느 브랜치의 끝이 이동하는가?
  저장소 상태 재현  (숫자는 커밋 번호)
  init "Alice Kim"             main=없음  |  HEAD=main(없음)  |  사용자=Alice Kim
  commit "Initial commit"      main=1  |  HEAD=main(1)  |  사용자=Alice Kim
  branch feature               main=1  feature=1  |  HEAD=main(1)  |  사용자=Alice Kim
  switch feature               main=1  feature=1  |  HEAD=feature(1)  |  사용자=Alice Kim
  init "Bora Park"             main=1  feature=1  |  HEAD=feature(1)  |  사용자=Bora Park
  commit "Add login feature"   main=1  feature=2  |  HEAD=feature(2)  |  사용자=Bora Park
  switch main                  main=1  feature=2  |  HEAD=main(1)  |  사용자=Bora Park
  init "Ada Lee"               main=1  feature=2  |  HEAD=main(1)  |  사용자=Ada Lee
  commit "Add payment feature" main=3  feature=2  |  HEAD=main(3)  |  사용자=Ada Lee
  실제 CLI 응답
  ancestors 00000002  →  Ancestors: 00000001
  ancestors 00000003  →  Ancestors: 00000001
  path 00000002 00000003  →  Path: 00000002 -> 00000001 -> 00000003
  확인  두 브랜치에서 만든 2와 3의 부모는 모두 1입니다.
```

</details>

**용어 풀이**

브랜치의 끝(tip)은 해당 이름이 가리키는 [마지막 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다. [포인터를 복사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)한다는 말은 두 브랜치가 같은 해시 값을 갖게 한다는 뜻입니다. 둘 중 하나에 새 커밋을 만들면 그 이름에 연결된 값만 바뀝니다.

**예제에 적용하기** — 1에서 `branch feature`를 실행하면 [main과 feature가 모두 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48)을 가리킵니다. HEAD는 main입니다. [`switch feature`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) 후 커밋하면 출력은 `[feature 00000002] Add login feature`이고 [feature만 2로 이동](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)합니다. main으로 돌아와 만든 [3의 부모가 여전히 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)이라는 점이 두 포인터의 독립성을 보여줍니다.

**판정 포인트.** 2와 3 사이의 경로는 [`2 → 1 → 3`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)입니다. [브랜치를 만들 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48) 커밋을 복제했다면 이 공통 부모 관계를 그대로 설명할 수 없습니다. [분기 시연 검증 · test_mini_git.py L45–72](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L72)

**더 살펴볼 점** — [브랜치별 끝](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)을 차례로 적으면 `(main, feature) = (1, 1) → (1, 2) → (3, 2) → (4, 2)`입니다. [SWITCH 자체](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52)는 두 값 모두 보존합니다. 존재하지 않는 이름으로 전환을 시도하면 [이름 확인 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L39-L42)에서 예외가 발생하므로 다음 커밋은 직전 브랜치에 기록됩니다. [브랜치별 끝 검증 · test_mini_git.py L93–112](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112)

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
python .\demo.py 1-2 --raw
```

**전체 CLI 기록에서 발췌**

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

<a id="q1-3"></a>

### 1-3. LOG에서 부모가 항상 자식보다 먼저 나오는가?

> **발표 답변** — [옵션 없는 LOG에서는 모든 부모가 자식보다 먼저 나옵니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95). [아직 출력하지 않은 부모가 0개인 커밋만 큐에 넣기 때문입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55). 5는 2만 기다리고 4는 2와 3을 기다리므로 연속 병합 예제의 순서는 1·2·3·5·4·6입니다. 날짜순과 작성자순 옵션은 이 순서를 보장하지 않습니다.

**코드로 확인하기**

[부모 우선 순서를 보장하는 것은 옵션 없는 LOG입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95). 날짜와 작성자 옵션은 각각 시각과 이름으로 전체 커밋을 정렬하므로 부모가 뒤에 나올 수도 있습니다.

<details>
<summary>코드 보기 · 기본 로그와 두 정렬 옵션의 차이 · repository.py 88–95행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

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

기본 LOG는 [아직 출력하지 않은 부모 수를 세고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46) [이 수가 0이 된 커밋만 큐에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 4는 부모 2와 3을 모두 기다리지만 5는 2만 기다립니다. 그래서 연속 병합 예제에서 5가 4보다 먼저 나옵니다.

<details>
<summary>코드 보기 · 병합 커밋이 준비되는 순간 · graph.py 48–55행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55)

```python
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

[전체 커밋에서 부모가 없는 모든 루트를 찾으므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L43-L46) 현재 브랜치와 끊긴 이력도 출력됩니다. 검증할 때는 전체 건수가 맞는지 확인한 다음 각 부모의 위치가 자식보다 앞서는지 봅니다.

<details>
<summary>코드 보기 · 여러 루트를 모두 찾는 반복문 · graph.py 40–46행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46)

```python
# remaining은 아직 출력하지 않은 부모 수(진입차수)다.
remaining = {}
ready = deque()
for commit_hash, commit in self.commits.items():
    remaining[commit_hash] = len(commit.parents)
    if remaining[commit_hash] == 0:
        ready.append(commit_hash)
```

</details>

**1-3 데모 실행과 실제 화면**

```powershell
python demo.py 1-3
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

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
```

</details>

```text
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
commit 00000001 (Alice Kim, 2026-12-17 12:30:15.642651+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:15.642651+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-17 12:30:15.642651+00:00)
Add payment feature
commit 00000005 (Ada Lee, 2026-12-17 12:30:15.642651+00:00)
Update login
commit 00000004 (Ada Lee, 2026-12-17 12:30:15.642651+00:00)
Merge branch 'feature'
commit 00000006 (Ada Lee, 2026-12-17 12:30:15.642651+00:00)
Merge branch 'feature'

mini-git> ancestors 00000006
Ancestors: 00000004, 00000003, 00000001, 00000002, 00000005

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 1-3 --explain
```

```text
=== 1-3  연속 병합과 부모 우선 로그 ===
  질문  두 번 병합한 뒤에도 모든 부모가 먼저 나오는가?
  실제 LOG 해시 순서   1, 2, 3, 5, 4, 6
  같은 이력에서 부모 관계 대조
  출력 1    부모 없음        아직 안 나온 부모 0개
  출력 2    부모 1         아직 안 나온 부모 0개
  출력 3    부모 1         아직 안 나온 부모 0개
  출력 5    부모 2         아직 안 나온 부모 0개
  출력 4    부모 3, 2      아직 안 나온 부모 0개
  출력 6    부모 4, 5      아직 안 나온 부모 0개
  확인  5는 2만 기다리고 4는 2와 3을 기다립니다. 6은 4와 5 모두 필요합니다.
```

</details>

**용어 풀이**

부모 우선은 부모와 자식의 상대적 순서를 정하는 제약입니다. 시각이 같아도 부모가 먼저 나와야 하고, 서로 조상 관계가 없는 형제끼리는 두 순서가 모두 가능합니다.

**예제에 적용하기** — [병합 직후 `log`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L90)의 해시 순서는 1, 2, 3, 4입니다. 부모 관계마다 위치를 대조합니다. 1이 2와 3보다 앞서고, [2와 3이 모두 4보다 앞섭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 각 커밋의 [작성자·시각·메시지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)도 함께 출력됩니다.

**추가 확인.** 번호 증가순 출력과 구분하려면 README의 [연속 병합 예제](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L33-L36)를 씁니다. 여기서는 [5가 4보다 먼저 준비](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55)되어 `1, 2, 3, 5, 4, 6`이 나옵니다. 그래도 모든 부모 우선 조건을 만족합니다.

**더 살펴볼 점** — 출력에서 각 해시의 위치를 기록한 뒤, 모든 부모 p와 자식 c에 대해 [`position[p] < position[c]`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L167-L170)인지 확인하면 됩니다. 2와 3 사이에는 선후 제약이 없습니다. 로그의 개수와 [서로 다른 해시 수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L146-L148)도 함께 확인해야 부모 조건만 만족한 채 일부 커밋이 누락되는 경우를 잡을 수 있습니다. [부모와 자식의 위치 비교 · test_mini_git.py L155–175](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L175)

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
python .\demo.py 1-3 --raw
```

**전체 CLI 기록에서 발췌**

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

두 번 병합한 예제에서 로그 순서가 1, 2, 3, 5, 4, 6인지 확인합니다. 기본 예제는 첫 병합까지의 순서입니다.

<a id="q1-4"></a>

### 1-4. PATH가 최소 간선 경로와 No path를 출력하는가?

> **발표 답변** — PATH는 [부모와 자식 양쪽으로 이동](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)하며 [이동 횟수가 가장 적은 경로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)를 찾습니다. 1→2→4와 1→3→4처럼 길이가 같으면 [사전순으로 앞선 1→2→4를 고릅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L114). [출발점과 목적지가 같으면 해시 하나](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86), [연결이 없으면 No path](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122), [없는 해시라면 Unknown commit](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)입니다.

**코드로 확인하기**

PATH는 먼저 [두 해시가 등록돼 있는지 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)합니다. 미등록이면 Unknown commit이고, [등록된 같은 해시 두 개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86)라면 이동할 필요가 없어서 해시 하나만 반환합니다.

<details>
<summary>코드 보기 · 같은 해시라도 존재부터 확인하는 이유 · graph.py 83–86행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86)

```python
self.get(start)
self.get(target)
if start == target:
    return [start]
```

</details>

서로 다른 두 커밋이면 [부모와 자식을 모두 이웃으로 보고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) [목적지에서 각 정점까지의 최소 이동 횟수를 기록합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99). 끝까지 출발점이 기록되지 않으면 [No path](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122)입니다.

<details>
<summary>코드 보기 · 경로 단절과 잘못된 입력의 차이 · graph.py 90–99행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)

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

[남은 거리를 1 줄이는 후보만 남기고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L109) [그중 사전순으로 가장 작은 해시를 고릅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L114). 1→2→4와 1→3→4는 모두 두 번 이동하므로 첫 갈림길에서 2가 이깁니다.

<details>
<summary>코드 보기 · 길이가 같을 때 2를 선택하는 조건 · graph.py 104–114행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L114)

```python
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

**1-4 데모 실행과 실제 화면**

```powershell
python demo.py 1-4
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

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
```

</details>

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

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 1-4 --explain
```

```text
=== 1-4  최단 경로, 동률, 연결 단절 ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  질문  최단 경로의 동률과 연결 단절은 어떻게 처리하는가?
  후보  1 → 2 → 4  /  1 → 3 → 4   (각 2회)  |  5는 독립 루트
  동률  |  path 00000001 00000004  |  Path: 00000001 -> 00000002 -> 00000004
  형제  |  path 00000002 00000003  |  Path: 00000002 -> 00000001 -> 00000003
  역방향  |  path 00000004 00000001  |  Path: 00000004 -> 00000002 -> 00000001
  단절  |  path 00000001 00000005  |  No path
  시작=끝  |  path 00000005 00000005  |  Path: 00000005
  없는 ID  |  path 00000001 deadbeef  |  Unknown commit: deadbeef
  확인  동률이면 2를 거칩니다. No path와 Unknown commit은 다릅니다.
```

</details>

**용어 풀이**

최단 경로는 이동 횟수가 가장 적은 경로입니다. 사전순은 문자열을 왼쪽부터 비교해 첫 차이가 작은 쪽을 고르는 규칙입니다. 이 구현은 [최단 거리 조건](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)을 만족한 후보에만 사전순을 적용합니다. [3-3 꼬리 질문에서 출발점부터 사전순으로 탐색하는 방법과 비교하기](#path-bfs-alternative)

**예제에 적용하기** — [`path 00000001 00000004`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L37-L41)에는 1→2→4, 1→3→4라는 2간선 경로가 있습니다. 1과 4 사이에 직접 연결이 없으므로 2가 최소입니다. 두 문자열이 처음 달라지는 자리에서 [2가 앞서므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113) 결과는 `00000001 -> 00000002 -> 00000004`입니다.

**경계 사례.** 5까지 만든 뒤 1→5는 [`No path`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L98-L99), 5→5는 [해시 5 하나](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86)입니다. 존재하지 않는 해시를 넣으면 [`Unknown commit`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21) 오류가 나므로 유효한 두 정점이 끊긴 경우와 구별할 수 있습니다.

**더 살펴볼 점** — [`path 00000002 00000003`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/demo.py#L37-L41)도 확인합니다. 2→1→3과 2→4→3 모두 두 간선입니다. 첫 번째는 [부모에서 자식으로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 방향을 바꾸고, 두 번째는 자식에서 부모로 방향을 바꿉니다. 이 중 [1이 4보다 앞서므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113) 전자가 선택됩니다. 형제 사이를 이동할 수 있다는 점과 동률 규칙을 한 번에 확인합니다. [모든 최단 후보와 대조 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)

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
python .\demo.py 1-4 --raw
```

**전체 CLI 기록에서 발췌**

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

<a id="q1-5"></a>

### 1-5. ANCESTORS는 모든 조상을 빠짐없이 출력하는가?

> **발표 답변** — [ANCESTORS는 시작점에서 부모만 따라가 만나는 모든 커밋을 한 번씩 반환합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72). 4에서 3과 2를 따라가면 두 경로 모두 1에 닿지만 [스택에 넣을 때 방문 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L66-L70)를 하므로 1은 한 번만 나옵니다. 4 자신을 제외한 순서는 3·1·2입니다. [루트는 No ancestors](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)입니다.

**코드로 확인하기**

조상은 부모를 한 번 이상 따라가서 만나는 커밋입니다. [스택은 마지막에 넣은 값을 먼저 꺼내므로 부모를 역순으로 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L60-L67). 4의 부모가 3과 2이면 2부터 넣어 3을 먼저 꺼내고 그 부모 1까지 내려갑니다.

<details>
<summary>코드 보기 · 스택과 부모 순서 · graph.py 60–67행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L60-L67)

```python
stack = [commit_hash]
visited = {commit_hash}
order = []
while stack:
    current = stack.pop()
    order.append(current)
    # 스택은 마지막에 넣은 것을 먼저 꺼낸다. 첫 부모가 먼저 나오도록 거꾸로 넣는다.
    for parent in reversed(self.commits[current].parents):
```

</details>

[부모를 스택에 넣을 때 방문했다고 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70)하므로 2에서 다시 만난 1은 건너뜁니다. 방문 순서 4·3·1·2에서 [시작점 4를 빼면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L71-L72) 3·1·2입니다. 루트는 자신을 빼면 빈 목록이어서 [No ancestors](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)가 됩니다.

<details>
<summary>코드 보기 · 방문 기록과 시작점 제외 · graph.py 67–72행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L72)

```python
    for parent in reversed(self.commits[current].parents):
        if parent not in visited:
            visited.add(parent)
            stack.append(parent)
# 맨 앞에 있는 시작 커밋은 자기 자신의 조상이 아니다.
return order[1:]
```

</details>

**1-5 데모 실행과 실제 화면**

```powershell
python demo.py 1-5
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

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
```

</details>

```text
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002

mini-git> ancestors 00000001
No ancestors

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 1-5 --explain
```

```text
=== 1-5  병합 조상과 공통 루트 ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  질문  직접 부모와 전체 조상은 어떻게 다른가?
  부모 방향  4 → 3 → 1  /  4 → 2 → 1
  병합  |  ancestors 00000004  |  Ancestors: 00000003, 00000001, 00000002
  루트  |  ancestors 00000001  |  No ancestors
  확인  공통 조상 1은 한 번만 나오고 시작점 4는 빠집니다.
```

</details>

**용어 풀이**

DFS(Depth-First Search, 깊이 우선 탐색)는 한 갈래를 따라가다가 더 진행할 수 없으면 남겨 둔 갈래로 돌아오는 방법입니다. 방문 집합은 이미 처리하기로 예약한 커밋을 기억해 중복을 막습니다.

**예제에 적용하기** — [`ancestors 00000004`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)의 결과는 3, 1, 2입니다. 직접 부모 3·2뿐 아니라 그 부모 1도 포함합니다. [스택에 넣을 때 방문 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L67-L70)를 하므로 공통 조상 1은 한 번만 나옵니다. [시작점 4](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L71-L72)와 다른 연결 성분의 5는 조상에 포함되지 않습니다.

**확인 방법.** 출력 순서는 [DFS 방문 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L72)이고 정답 집합은 {1, 2, 3}입니다. 루트 1에 같은 명령을 주면 [`No ancestors`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129)입니다.

**더 살펴볼 점** — [스택의 오른쪽](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L70)을 꺼내는 방향으로 쓰면 `[4] → [2, 3] → [2, 1] → [2] → []`입니다. 2를 꺼냈을 때 [부모 1은 이미 방문](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L68-L70)했습니다. 방문 집합이 없으면 병합이 반복되는 그래프에서 같은 조상으로 이어지는 경로마다 탐색을 되풀이하게 됩니다. [긴 이력 확인 · test_mini_git.py L185–194](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L185-L194)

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
python .\demo.py 1-5 --raw
```

**전체 CLI 기록에서 발췌**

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

<a id="q1-6"></a>

### 1-6. 키워드·작성자 검색과 날짜·작성자 정렬이 동작하는가?

> **발표 답변** — [메시지 검색은 대소문자를 무시하되 단어 순서와 연속성을 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L36-L62)하고, [작성자 검색은 대소문자를 포함한 전체 이름으로 일치 여부를 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L34)합니다. 그래서 LOGIN FEATURE는 2, Ada Lee는 3·4를 찾습니다. [정렬은 모든 커밋을 대상으로 하며](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95) 예제의 날짜순은 1·2·3·4, 작성자순은 3·4·1·2입니다. [동률인 3과 4의 등록 순서도 유지됩니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37).

**코드로 확인하기**

메시지는 [소문자로 바꿔 단어별 후보를 찾고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L38-L48) [검색 문구와 길이가 같은 구간을 한 칸씩 비교합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79). 그래서 LOGIN FEATURE는 2와 일치하지만 단어를 뒤집은 FEATURE LOGIN은 일치하지 않습니다.

<details>
<summary>코드 보기 · 단어가 연속으로 나오는지 확인 · index.py 72–79행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)

```python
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

[따옴표 밖에 있는 --author=는 작성자 옵션](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L134-L143)입니다. [작성자 전체 이름을 키로 조회](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L34)하므로 Ada Lee와 정확히 일치하는 3·4만 남습니다. 작성자 검색은 대소문자도 구분합니다.

<details>
<summary>코드 보기 · 작성자명은 원래 문자열로 조회 · index.py 29–34행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L34)

```python
    if commit.author not in self.authors:
        self.authors[commit.author] = {}
    self.authors[commit.author][commit.hash] = None

def by_author(self, author: str) -> Iterator[str]:
    return iter(self.authors.get(author, {}))
```

</details>

반면 [LOG는 모든 커밋을 그대로 두고 비교 기준만 바꿔 병합 정렬합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95). 시연에서 날짜순은 1·2·3·4, 작성자순은 Ada, Alice, Bora 순으로 3·4·1·2입니다. Ada의 두 기록은 [같은 키에서 왼쪽을 먼저 골라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) 3, 4 순서를 유지합니다.

<details>
<summary>코드 보기 · 정렬 기준만 바뀌고 출력 대상은 동일 · repository.py 88–95행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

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

**1-6 데모 실행과 실제 화면**

```powershell
python demo.py 1-6
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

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
```

</details>

```text
mini-git> search login
commit 00000002 (Bora Park, 2026-12-17 12:30:15.939326+00:00)
Add login feature

mini-git> search "LOGIN FEATURE"
commit 00000002 (Bora Park, 2026-12-17 12:30:15.939326+00:00)
Add login feature

mini-git> search "feature login"
No matches

mini-git> search --author="Ada Lee"
commit 00000003 (Ada Lee, 2026-12-17 12:30:15.939326+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:15.939326+00:00)
Merge branch 'feature'

mini-git> log --sort-by=date
commit 00000001 (Alice Kim, 2026-12-17 12:30:15.939326+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:15.939326+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-17 12:30:15.939326+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:15.939326+00:00)
Merge branch 'feature'

mini-git> log --sort-by=author
commit 00000003 (Ada Lee, 2026-12-17 12:30:15.939326+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:15.939326+00:00)
Merge branch 'feature'
commit 00000001 (Alice Kim, 2026-12-17 12:30:15.939326+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:15.939326+00:00)
Add login feature

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 1-6 --explain
```

```text
=== 1-6  키워드와 작성자 검색, 두 가지 정렬 ===
  질문  SEARCH와 LOG는 결과 수와 순서가 어떻게 다른가?
  작성자  1 Alice Kim  /  2 Bora Park  /  3, 4 Ada Lee
  메시지  2 Add login feature  /  3 Add payment feature
  search login                →  2
  search "LOGIN FEATURE"      →  2
  search "feature login"      →  No matches
  search --author="Ada Lee"   →  3, 4
  log --sort-by=date          →  1, 2, 3, 4
  log --sort-by=author        →  3, 4, 1, 2
  확인  역순 문구는 탈락합니다. 작성자순에서도 Ada의 3 다음은 4입니다.
```

</details>

**용어 풀이**

토큰은 메시지를 [공백에서 자른 단어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22) 하나입니다. 구문은 [연속한 여러 토큰](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)입니다. 정렬 키는 두 기록의 순서를 결정하기 위해 꺼내는 값으로 여기서는 [시각 또는 작성자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)입니다.

**왜 Ada Lee의 커밋은 4보다 3이 먼저 나오나요?** [커밋 3이 등록된 뒤에야 이를 부모로 둔 4를 등록할 수 있습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L36). [작성자순 LOG는 등록 순서대로 커밋을 받아 이름만 비교합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95). 두 이름이 같으므로 [병합 정렬이 입력 순서 3 → 4를 유지합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37). 이처럼 동률일 때 입력 순서를 지키는 성질이 [안정성](#q3-4)입니다. 숫자 3과 4의 크기는 비교하지 않습니다.

**예제에 적용하기** — 검색은 [조건을 만족한 커밋만 반환](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L131-L146)하고, 정렬은 [전체 커밋의 표시 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)를 바꿉니다. 예를 들어 [작성자 검색](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34)은 Ada의 두 건으로 끝나지만 [작성자 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L95)은 Ada의 두 건 뒤에 Alice와 Bora까지 이어집니다.

| 입력 | 병합 직후의 결과 | 확인 의미 |
| --- | --- | --- |
| `search "LOGIN FEATURE"` | 2 | [소문자 토큰과 연속 구문](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L60-L62)으로 일치 |
| `search --author="Ada Lee"` | 3, 4 | [공백이 있는 작성자명](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L134-L139) 전체가 일치 |
| `log --sort-by=date` | 예제 실행에서 1, 2, 3, 4 | [UTC 생성 시각 오름차순](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L93-L94), 동률이면 생성 순서 |
| `log --sort-by=author` | 3, 4, 1, 2 | Ada, Alice, Bora 순서이며 Ada의 두 커밋은 [생성 순서 유지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) |

[검색 후보와 구문 · index.py L33–79](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L79) [날짜와 작성자 키 · repository.py L88–95](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

**꼬리질문.** `login,`의 [쉼표는 토큰에 남습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22). `search "feature login"`은 예제에서 [순서가 달라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L74-L79) `No matches`입니다. 작성자명은 [대소문자를 구분합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34).

**더 살펴볼 점** — [`search "--author=Bob"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L140-L143)은 메시지에 등장한 토큰을 찾고 [`search --author="Bob"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L134-L139)은 작성자명을 찾습니다. 따옴표를 해석한 결과가 같아도 원래 입력의 [옵션 위치](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L38-L44)가 다릅니다. 날짜 정렬은 실제 생성 순서와 우연히 같을 수 있어, [시각을 5초·10초·1초·10초](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L141-L145)로 주입한 테스트로도 비교합니다. 기대 순서는 [03, 01, 02, 04](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L149)입니다. [옵션 회귀 검사 · test_mini_git.py L38–44](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L38-L44) [시각 동률 검사 · test_mini_git.py L139–151](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L139-L151)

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
python .\demo.py 1-6 --raw
```

**전체 CLI 기록에서 발췌**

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

<a id="storage-head"></a>

<a id="q2-1"></a>

### 2-1. 커밋 저장소, 브랜치, HEAD, 사용자를 어떻게 분리했는가?

> **발표 답변** — [Commit은 한 시점의 기록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)이고 [CommitGraph는 해시로 기록과 자식 목록을 찾는 두 딕셔너리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)입니다. [branches는 브랜치 이름별 마지막 해시를 저장](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24)합니다. HEAD 역할을 하는 current_branch는 선택한 이름이고 [head는 그 이름으로 조회한 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다. [현재 사용자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32)와 [커밋을 만들 당시의 작성자](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)를 분리해 두므로 Ada가 Bora의 커밋 2에서 작업을 이어 가면 새 커밋의 부모는 2, 작성자는 Ada입니다. 2의 작성자는 여전히 Bora입니다.

**코드로 확인하기**

[Commit은 해시, 메시지, 작성자, 생성 시각, 부모 해시를 묶은 기록입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22). 부모는 순서가 고정된 튜플로 저장합니다. 루트는 부모가 없고, 일반 커밋은 직전 커밋 하나, [병합 커밋은 현재 끝과 상대 끝 두 개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86)를 부모로 갖습니다.

<details>
<summary>코드 보기 · 커밋에 고정되는 다섯 필드 · models.py 13–22행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)

```python
@dataclass(frozen=True)
class Commit:
    """커밋 하나의 기록. frozen=True로 생성 후 필드 재할당을 막는다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    # 부모 해시를 생성 당시 순서로 보관한다. 루트는 (), 병합은 (현재, 상대)다.
    parents: tuple[str, ...]
```

</details>

[CommitGraph에는 딕셔너리가 두 개 있습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16). `commits`는 해시로 커밋 한 건을 찾고, `children`은 부모 해시로 자식 해시 목록을 찾습니다. 2의 부모가 1이면 [1의 자식 목록에도 2를 넣기 때문에](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L30-L36) 자식을 찾으려고 모든 커밋을 훑을 필요가 없습니다.

<details>
<summary>코드 보기 · 해시로 커밋과 자식 목록 찾기 · graph.py 14–21행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L21)

```python
def __init__(self) -> None:
    self.commits: dict[str, Commit] = {}
    self.children: dict[str, list[str]] = {}

def get(self, commit_hash: str) -> Commit:
    if commit_hash not in self.commits:
        raise CommandError(f"Unknown commit: {commit_hash}")
    return self.commits[commit_hash]
```

</details>

브랜치는 작업 이력의 끝을 가리키는 이름입니다. [`branches`는 이름을 마지막 해시에 연결하는 딕셔너리이고, `current_branch`는 현재 선택한 이름을 담는 문자열입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L20-L24). main과 feature가 둘 다 1을 가리킬 수 있어서 해시만으로는 다음에 어느 브랜치를 옮길지 알 수 없습니다.

<details>
<summary>코드 보기 · 브랜치 이름과 해시를 따로 보관하는 곳 · repository.py 17–24행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24)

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

이 구현에서 HEAD 역할을 하는 값은 **현재 선택한 이름**입니다. [`repo.head`는 그 이름으로 찾은 마지막 커밋 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)입니다. 예를 들어 현재 이름이 feature이면 `branches["feature"]`를 읽습니다. [SWITCH로 이름만 변경해도](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) 조회 결과가 달라지는 이유입니다.

<details>
<summary>코드 보기 · HEAD가 가리키는 해시를 읽는 한 줄 · repository.py 34–37행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)

```python
@property
def head(self) -> str | None:
    """현재 브랜치 끝의 커밋 해시. 초기화 직후에는 아직 커밋이 없어 None이다."""
    return self.branches[self.current_branch]
```

</details>

[`Repository.author`는 마지막 INIT에서 설정한 사용자 이름](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32)입니다. 이 값은 **다음 기록을 누가 만들지** 정합니다. [브랜치를 전환해도 사용자 이름은 바뀌지 않습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52).

<details>
<summary>코드 보기 · 다음 커밋 작성자를 정하는 INIT · repository.py 26–32행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32)

```python
def init(self, author: str) -> bool:
    """최초 INIT에서만 빈 main을 만든다. 이후 INIT은 작성자만 바꾼다."""
    first_init = self.author is None
    if first_init:
        self.branches["main"] = None
    self.author = author
    return first_init
```

</details>

[`Commit.author`는 커밋을 만들 때 복사한 이름](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)입니다. Ada가 Bora의 커밋 2가 있는 feature로 옮겨 새 커밋 5를 만들면 [부모는 2](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76), 작성자는 Ada입니다. [feature만 5로 옮겨지고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68) main과 2의 작성자는 그대로입니다. 이렇게 현재 작업 위치와 사용자를 바꿔도 과거 이력이 보존됩니다.

<details>
<summary>코드 보기 · 작성자를 기록하고 선택한 브랜치만 옮기는 순서 · repository.py 54–68행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L68)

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
```

</details>

**2-1 데모 실행과 실제 화면**

```powershell
python demo.py 2-1
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 2-1  브랜치 전환과 작성자 변경 ===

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
```

</details>

```text
mini-git> switch feature
Switched to branch: feature

mini-git> commit "Continue feature"
[feature 00000005] Continue feature

mini-git> init Kim
Updated current user.
Current branch: feature
Current user: Kim

mini-git> log
commit 00000001 (Alice Kim, 2026-12-17 12:30:16.044880+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:16.044880+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-17 12:30:16.044880+00:00)
Add payment feature
commit 00000005 (Ada Lee, 2026-12-17 12:30:16.044880+00:00)
Continue feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:16.044880+00:00)
Merge branch 'feature'

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 2-1 --explain
```

```text
=== 2-1  HEAD와 현재 사용자는 어떻게 다른가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  병합 직후        main=4  feature=2  |  HEAD=main(4)  |  사용자=Ada Lee
  SWITCH feature   main=4  feature=2  |  HEAD=feature(2)  |  사용자=Ada Lee
  이전 커밋 2의 작성자 = Bora Park
  COMMIT 후        main=4  feature=5  |  HEAD=feature(5)  |  사용자=Ada Lee
  새 커밋 5의 부모 = 2, 작성자 = Ada Lee
  INIT Kim 후      main=4  feature=5  |  HEAD=feature(5)  |  사용자=Kim
  저장된 커밋 5의 작성자 = Ada Lee
  확인  SWITCH는 위치만, INIT은 다음 작성자만 바꿉니다.
```

</details>

**각 값은 어디에 들어갈까요?**

딕셔너리(`dict`)는 이름표인 **키**를 주면 그에 연결된 **값**을 돌려주는 자료구조입니다. 아래는 1에서 2와 3이 갈라진 뒤 main에서 둘을 병합해 4를 만든 상태입니다. 이해를 돕기 위해 해시에서 앞의 0은 생략했습니다.

| 알고 싶은 것 | 저장 위치와 자료형 | 예시 값과 의미 |
|---|---|---|
| 4에는 어떤 정보가 있나? | [`graph.commits` · 해시 → Commit](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L21) | `commits["4"]`는 4의 메시지, 작성자, 시각과 부모를 담은 객체입니다. |
| 4보다 앞선 두 작업은 무엇인가? | [`Commit.parents` · 튜플](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L17-L22) | `("3", "2")`입니다. 튜플은 원소 순서를 유지하고 생성 후 원소를 바꿀 수 없습니다. |
| 1에서 파생된 커밋은 무엇인가? | [`graph.children` · 부모 해시 → 자식 해시 리스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L30-L36) | `children["1"]`은 `["2", "3"]`입니다. 새 자식이 생길 때마다 뒤에 추가합니다. |
| 브랜치별로 어디까지 작업했나? | [`branches` · 이름 → 해시 또는 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L20-L22) | `{"main": "4", "feature": "2"}`입니다. 첫 커밋이 없는 브랜치의 값은 `None`입니다. |
| 지금 어느 브랜치에 쓰나? | [`current_branch` · 문자열](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) | `"main"`입니다. SWITCH를 실행하면 이 이름이 바뀝니다. |
| 여기서 이어 갈 커밋은 무엇인가? | [`head` · 읽을 때 계산하는 속성](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37) | `branches[current_branch]` → `branches["main"]` → `"4"`입니다. |
| 다음 커밋 작성자는 누구인가? | [`Repository.author` · 문자열 또는 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32) | 초기화 전에는 `None`, 마지막 INIT이 Ada였다면 `"Ada Lee"`입니다. |
| 커밋 2를 만든 사람은 누구인가? | [`Commit.author` · 문자열](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22) | 2를 만들 때 저장한 `"Bora Park"`입니다. |

**왜 HEAD에 해시 하나만 저장하지 않나요?**

[BRANCH는 현재 해시를 새 이름에 복사합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48). 이때 main과 feature가 모두 1을 가리킬 수 있습니다. 해시 1만 기억하면 다음 커밋을 만들 때 두 이름 중 어느 쪽을 옮길지 알 수 없습니다. 그래서 [선택한 브랜치 이름을 키로 사용해 그 브랜치의 값만 바꿉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69).

반대로 이름과 해시를 독립된 필드로 저장하면 둘 중 하나만 갱신할 위험이 있습니다. [`@property`로 만든 `head`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L34-L37)는 `repo.head`라고 읽을 때마다 현재 이름으로 해시를 찾습니다. 별도의 HEAD 해시를 동기화할 필요가 없습니다.

**사용자가 바뀌는 시점과 부모가 정해지는 시점**

| 작업 | 선택한 이름 | main 끝 | feature 끝 | 현재 사용자 | 확인할 변화 |
|---|---|---|---|---|---|
| 병합 직후 | main | 4 | 2 | Ada | 4의 부모는 3과 2입니다. |
| [SWITCH feature](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52) | feature | 4 | 2 | Ada | `head`가 4에서 2로 바뀝니다. 2의 작성자는 Bora입니다. |
| [COMMIT으로 5 생성](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76) | feature | 4 | 5 | Ada | 5의 부모는 2이고 작성자는 Ada입니다. |
| [INIT "Kim"](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32) | feature | 4 | 5 | Kim | 5의 작성자는 Ada로 유지됩니다. 다음 커밋에 Kim이 들어갑니다. |

마지막 두 행은 아래 함수 직접 호출 결과 이후에 작업을 이어 갔을 때의 예입니다. 함수 직접 호출 결과의 마지막 행 `feature 00000002 Ada Lee Bora Park`는 왼쪽부터 **선택한 이름 → 현재 해시 → 다음 작성자 → 그 해시를 만든 작성자** 순서입니다.

**초기화 전에도 main이라는 이름이 있는데 왜 LOG를 못 쓰나요?** [생성 직후에는 이름만 main이고 브랜치 표는 비어 있습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24). 이때 [CLI가 저장소 명령을 거부합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L78-L79). [첫 INIT](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L26-L32)이 끝나면 표에 main이 생기고 값은 `None`입니다. 이제 LOG는 정상 실행되며 [기록이 없어 No commits를 출력합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55).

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

**함수 직접 호출 결과**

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

<a id="q2-2"></a>

### 2-2. 해시로 어떻게 빠르게 찾고 중복·충돌을 막는가?

> **발표 답변** — [커밋 ID를 딕셔너리 키로 사용해 평균 O(1)에 조회합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21). 정상적인 한 세션에서는 [번호를 1씩 늘려 ID가 겹치지 않게 합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69). 같은 커밋을 다시 넣든 다른 내용에 같은 ID를 붙이든 [이미 있는 ID이면 저장 전에 ValueError를 냅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L26). 서로 다른 키의 파이썬 내부 해시 충돌은 딕셔너리가 처리합니다. 프로그램의 중복 검사가 내부 해시값까지 비교하는 것은 아닙니다.

**코드로 확인하기**

여기서 해시는 커밋을 구분하는 문자열 ID입니다. [카운터를 1에서 시작](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L20-L24)해 [최소 8자리 16진수로 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)하고, [등록에 성공하면 1 증가](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)시킵니다. 같은 메시지를 두 번 기록해도 ID는 달라집니다.

<details>
<summary>코드 보기 · ID가 메시지와 무관하게 정해지는 곳 · repository.py 54–63행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L63)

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
```

</details>

[해시를 키로 딕셔너리를 조회](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)하므로 평균 O(1)에 기록을 찾습니다. 없는 ID를 읽으면 CommandError가 나고, [기존 ID를 다시 등록하면 덮어쓰기 전에 ValueError가 납니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L26). 중복을 거부할 뿐 새 번호를 자동으로 다시 뽑지는 않습니다.

<details>
<summary>코드 보기 · 조회 실패와 중복 등록의 차이 · graph.py 18–26행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L26)

```python
def get(self, commit_hash: str) -> Commit:
    if commit_hash not in self.commits:
        raise CommandError(f"Unknown commit: {commit_hash}")
    return self.commits[commit_hash]

def add(self, commit: Commit) -> None:
    """모든 검사가 끝난 뒤에만 새 커밋과 연결 정보를 함께 등록한다."""
    if commit.hash in self.commits:
        raise ValueError(f"Duplicate commit: {commit.hash}")
```

</details>

[새 저장소는 빈 그래프와 1부터 시작하는 카운터를 다시 만듭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24). 세션 안에서는 번호가 겹치지 않고 테스트를 재현하기 쉽지만, 서로 다른 세션의 00000001이 같은 작업이라는 뜻은 아닙니다.

<details>
<summary>코드 보기 · 새 세션마다 같은 번호가 나오는 이유 · repository.py 17–24행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24)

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

**2-2 데모 실행과 실제 화면**

```powershell
python demo.py 2-2
```

```text
=== 2-2  같은 메시지로 두 번 커밋해도 ID가 다른가? ===

mini-git> init Ada
Initialized repository.
Current branch: main
Current user: Ada

mini-git> commit same
[main 00000001] same

mini-git> commit same
[main 00000002] same

mini-git> log
commit 00000001 (Ada, 2026-12-17 12:30:16.183452+00:00)
same
commit 00000002 (Ada, 2026-12-17 12:30:16.183452+00:00)
same

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 2-2 --explain
```

```text
=== 2-2  같은 해시를 다시 넣을 수 있는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  조회 00000002 → Add login feature
  등록 전  건수=4  다음 번호=5
  재등록  ValueError  Duplicate commit: 00000002
  등록 후  건수=4  다음 번호=5
  확인  중복 예외 전후의 건수와 다음 번호를 비교하세요.
```

</details>

**용어 풀이**

딕셔너리는 키 하나로 연결된 값을 찾는 표입니다. 이 과제의 hash는 커밋을 구별하는 [문자열 ID](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)입니다. 딕셔너리는 내부에서 이 문자열을 해시 함수에 넣어 저장 위치를 찾습니다. 두 값의 역할이 다릅니다.

**예제에 적용하기** — [`graph.commits[commit_hash]`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)의 키는 해시 문자열, 값은 커밋 레코드이므로 평균 조회 비용은 O(1)입니다. ID 발급기는 1부터 증가하는 정수를 [최소 8자리 16진수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)로 표현합니다. 같은 세션 안에서 [카운터](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68)를 다시 쓰지 않으며 그래프 삽입 단계에서도 [이미 존재하는 키](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)를 검사합니다.

**한계.** 같은 메시지를 두 번 써도 [ID가 다르고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L68), 새 프로세스의 첫 커밋은 [다시 00000001](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L21-L24)입니다. 세션 간 동일한 문자열을 같은 내용의 증거로 사용할 수 없습니다. 중복 ID로 직접 삽입하면 기존 값을 덮어쓰기 전에 [ValueError](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)가 발생합니다.

**더 살펴볼 점** — 해시 문자열이 같은 경우와 딕셔너리 내부 해시값이 우연히 같은 경우는 구분합니다. 전자는 [같은 ID의 재등록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26)으로 거부합니다. 후자는 딕셔너리가 실제 키의 동등성까지 검사해 구별합니다. [`08x`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)의 8은 최소 표시 폭이어서 8자리를 넘겨도 상위 자릿수를 잘라내지 않습니다.

**예를 들어 10번째 커밋은 왜 `0000000a`인가요?**

[`08x`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)에서 `x`는 소문자 16진수, `8`은 최소 글자 수, `0`은 빈자리를 왼쪽부터 채우는 문자입니다. 10은 16진수로 a이므로 앞에 0 일곱 개가 붙습니다. 메시지가 달라도 카운터가 같다면 같은 ID가 나옵니다. 따라서 이 ID만 비교해서 파일 내용이나 메시지가 같은지 판단할 수 없습니다.

| 질문 | 실제로 검사하는 곳 | 처리 결과 |
|---|---|---|
| 없는 해시를 읽으면? | [`get`에서 딕셔너리 키 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21) | `CommandError`가 발생합니다. |
| 이미 있는 해시로 새 기록을 넣으면? | [`add`에서 저장 전에 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L26) | `ValueError`가 발생하고 원본이 남습니다. |
| 부모가 중복되거나 존재하지 않으면? | [부모 검증](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L27-L32) | 중복은 `ValueError`, 미등록 부모는 `CommandError`입니다. 검증이 끝나야 커밋을 넣습니다. |

아래 함수 직접 호출의 중복 실험은 그래프에 직접 같은 객체를 넣습니다. [저장소의 다음 번호를 늘리는 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)는 실행하지 않으므로 마지막 출력이 `4 5`입니다.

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

**함수 직접 호출 결과**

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

<a id="q2-3"></a>

### 2-3. 커밋 추가 시 역색인을 언제, 어떻게 갱신하는가?

> **발표 답변** — [커밋을 그래프에 넣은 직후, 브랜치를 옮기기 전에 역색인을 갱신합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69). 그래서 새 커밋을 즉시 검색할 수 있습니다. [단어는 소문자로 바꾸고 중복을 제거하며 작성자명은 그대로 저장합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31). [안쪽 딕셔너리의 키는 커밋 ID이고 값은 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L18)입니다. 키만으로 중복 방지, 삽입 순서 유지, 평균 O(1)의 포함 검사가 가능하기 때문입니다. [단어 하나는 색인에서 바로 답을 얻지만](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L49-L51), 여러 단어는 색인에 위치 정보가 없어 [모든 단어가 있는 커밋만 추린 뒤 원문에서 순서와 연속성을 확인합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L53-L62).

**꼬리질문. 커밋 등록 순서가 유지되는데 왜 메시지를 다시 읽나요?**

[안쪽 딕셔너리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L27)가 기억하는 순서는 **커밋이 등록된 순서**입니다. 한 메시지 안에서 단어가 몇 번째에 나왔는지, 몇 번 나왔는지는 저장하지 않습니다.

- [`SEARCH login`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L38-L51)은 `login` 목록에 ID가 있다는 사실만으로 일치가 확정됩니다. 검색 중 원문을 재검사하지 않습니다. [CLI가 결과를 화면에 표시할 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L142-L146)는 해당 ID로 커밋을 가져옵니다.
- [`SEARCH "login feature"`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L41-L57)는 각 단어의 ID 목록 중 가장 짧은 목록부터 순회합니다. [나머지 목록에도 같은 ID가 있는지 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L65-L69)한 뒤, 통과한 후보만 [원문을 두 단어씩 한 칸 옮겨 가며 비교](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)합니다.

| 커밋 | 원본 메시지 | 두 단어가 모두 있는가? | 원문 검사 결과 |
|---|---|---|---|
| A | `login feature added` | 예 | 순서대로 붙어 있어 반환 |
| B | `feature login added` | 예 | 순서가 반대여서 제외 |
| C | `login new feature added` | 예 | 중간에 `new`가 있어 제외 |
| D | `login added` | 아니요 | 후보에서 제외되어 원문을 읽지 않음 |

이 예에서 `login` 목록은 A·B·C·D, `feature` 목록은 A·B·C입니다. 따라서 **원문을 검사하는 대상은 A·B·C이고 최종 결과는 A 하나**입니다. C에서 비교하는 구간은 `login new`, `new feature`, `feature added`입니다. 어느 구간도 `login feature`와 같지 않습니다.

**같은 단어를 두 번 검색하면요?** `SEARCH "login login"`은 [색인 조회만 한 번 하고 검색 문구는 두 단어로 유지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L43-L51)합니다. 따라서 `login` 한 번만 있는 메시지는 통과하지 못합니다.

**코드로 확인하기**

역색인은 단어나 작성자에서 커밋 ID를 찾는 표입니다. [COMMIT과 MERGE가 모두 _record를 호출](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L86)하고, 이 함수는 [그래프에 넣은 직후 색인을 갱신한 다음 브랜치와 번호를 바꿉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69). 그래서 병합 직후에도 해당 기록을 검색할 수 있습니다.

<details>
<summary>코드 보기 · 한 번 저장할 때 갱신하는 네 값 · repository.py 65–69행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)

```python
self.graph.add(commit)
self.index.add(commit)
self.branches[self.current_branch] = commit.hash
self.next_id += 1
return commit
```

</details>

[메시지는 소문자로 바꿔 공백에서 나누고 중복 단어를 제거합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22-L27). Login login feature라면 login과 feature에 ID가 한 번씩 들어갑니다. [작성자 표에는 원래 이름 전체를 키로 사용합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L31).

<details>
<summary>코드 보기 · 메시지와 작성자 처리 방식의 차이 · index.py 20–31행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31)

```python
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
```

</details>

[각 단어 아래에는 커밋 해시를 키로 쓰는 딕셔너리가 있습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L18). 검색 순서는 등록 순서로 유지하고 [해시의 포함 여부를 빠르게 검사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L65-L69)할 수 있습니다. 원문은 [문구를 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L59-L62)하거나 [결과를 표시할 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146) 그래프에서 가져옵니다.

<details>
<summary>코드 보기 · 안쪽 딕셔너리에 해시를 키로 쓰는 이유 · index.py 14–18행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L18)

```python
def __init__(self) -> None:
    # 예시: {"login": {"00000002": None}}. 안쪽 사전은 키만 사용한다.
    # 같은 해시를 다시 넣어도 중복되지 않고 처음 추가한 순서가 유지된다.
    self.keywords: dict[str, dict[str, None]] = {}
    self.authors: dict[str, dict[str, None]] = {}
```

</details>

**2-3 데모 실행과 실제 화면**

```powershell
python demo.py 2-3
```

```text
=== 2-3  저장 전후의 단어 검색과 문구 검색 ===

mini-git> init "Ada Lee"
Initialized repository.
Current branch: main
Current user: Ada Lee

mini-git> search login
No matches

mini-git> commit "Login login feature"
[main 00000001] Login login feature

mini-git> search login
commit 00000001 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
Login login feature

mini-git> commit "feature login added"
[main 00000002] feature login added

mini-git> commit "login new feature added"
[main 00000003] login new feature added

mini-git> commit "login added"
[main 00000004] login added

mini-git> search login
commit 00000001 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
Login login feature
commit 00000002 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
feature login added
commit 00000003 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
login new feature added
commit 00000004 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
login added

mini-git> search "login feature"
commit 00000001 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
Login login feature

mini-git> search "login login"
commit 00000001 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
Login login feature

mini-git> search --author="Ada Lee"
commit 00000001 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
Login login feature
commit 00000002 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
feature login added
commit 00000003 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
login new feature added
commit 00000004 (Ada Lee, 2026-12-17 12:30:16.318794+00:00)
login added

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 2-3 --explain
```

```text
=== 2-3  커밋 직후 검색할 수 있는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  저장 전  login → 2
  저장한 메시지  5  Login login feature
  저장 후  login → 2, 5
  작성자 Ada Lee → 3, 4, 5
  병합 메시지 merge → 4
  확인  login이 두 번 있어도 새 ID는 한 번만 등록됩니다.
```

</details>

**용어 풀이**

역색인(Inverted Index)은 단어에서 그 단어가 나온 기록들로 거슬러 찾아가는 표입니다. 특정 단어에 연결된 ID 모음을 포스팅 목록이라고 합니다. 예컨대 add를 키로 찾으면 2와 3을 얻습니다.

**예제에 적용하기** — `Repository._record`가 레코드를 생성하고 그래프에 추가한 직후 [`index.add(commit)`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L66)을 호출합니다. 이후 [브랜치 끝과 다음 ID](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L67-L68)를 갱신합니다. 일반 커밋과 병합 커밋이 [같은 기록 경로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L86)를 사용하므로 병합 직후에도 작성자와 메시지로 검색할 수 있습니다.

**예시.** 메시지 `Login login feature`는 [소문자 토큰](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22-L27) login과 feature에 각각 같은 커밋 ID 하나를 등록합니다. 별도의 [작성자 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L31)에도 그 ID를 등록합니다. 이렇게 쓰기 시점에 비용을 지불하면 다음 조회에서 [전체 메시지를 읽는 일을 줄입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51).

**더 살펴볼 점** — 정렬이나 출력 시점까지 색인을 미루면 막 생성한 커밋이 첫 검색에서 빠질 수 있습니다. 현재는 [`graph.add → index.add → branches 갱신 → next_id 증가`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L68) 순서입니다. [후보 제한 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L125-L138)에서는 관련 없는 해시의 원문을 읽으려 하면 즉시 실패하도록 만들어 전체 순회 여부까지 확인합니다. [불필요한 조회 차단 · test_mini_git.py L125–138](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L125-L138)

**색인에는 실제로 어떤 값이 들어가나요?**

커밋 2의 메시지가 `Login login feature`, 작성자가 Bora라고 가정합니다. 아래는 해당 커밋을 등록한 직후의 예입니다.

| 단계 | 값 | 이유 |
|---|---|---|
| [단어 분리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L22-L24) | `["login", "login", "feature"]` | 소문자로 바꾼 뒤 공백으로 자릅니다. |
| [중복을 없애고 키 등록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L24-L27) | `keywords["login"] = {"00000002": None}` | 같은 메시지에 login이 두 번 있어도 검색 결과는 한 건입니다. |
| [작성자 등록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L29-L31) | `authors["Bora"] = {"00000002": None}` | 이름은 원문 그대로 한 개의 키가 됩니다. |

안쪽 딕셔너리에서 중요한 정보는 **키인 커밋 ID**입니다. [값으로 둔 None](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L14-L18)은 자리를 채울 뿐입니다. 키를 쓰면 중복 없이 등록 순서를 유지하고, [특정 ID가 포함됐는지도 빠르게 검사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L65-L69)할 수 있습니다. 원문을 여러 번 복사하지 않고 [출력할 때 ID로 원본을 가져옵니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146).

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

**함수 직접 호출 결과**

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

<a id="q2-4"></a>

### 2-4. LOG, PATH, ANCESTORS의 탐색을 어떻게 재사용하는가?

> **발표 답변** — 세 명령은 [커밋을 등록할 때 한 번 만들어 둔 부모·자식 연결 정보](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L36)를 같은 `CommitGraph`에서 재사용합니다. 예를 들어 [기본 LOG](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L43-L55)와 [PATH](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)는 같은 자식 목록을 읽으므로 자식을 찾을 때마다 전체 커밋을 다시 뒤질 필요가 없습니다. 함수도 공유합니다. [PATH](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L86)와 [ANCESTORS](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L61)는 같은 [`get()`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)으로 입력한 커밋이 존재하는지 검사합니다. PATH 안에서는 [거리 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L88-L97)과 [경로 복원](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)이 모두 `_neighbors()`를 호출합니다. 다만 **세 명령이 하나의 탐색 함수를 돌려 쓰지는 않습니다.** 기본 LOG는 부모가 모두 출력된 커밋을 고르고, PATH는 양방향으로 이동하며, ANCESTORS는 부모만 따라가야 하기 때문입니다.

**명령의 역할** — 기본 LOG는 전체 이력을 부모 우선으로 출력하고, PATH는 두 커밋 사이의 최단 경로를 찾고, ANCESTORS는 한 커밋의 모든 조상을 찾습니다.

**같은 코드를 실제로 어디서 다시 호출하나요?**

| 재사용 범위 | 호출하는 곳 | 한곳에서 처리하는 규칙 |
|---|---|---|
| CLI와 평가 데모 | [CLI의 세 명령](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L106-L129)과 [2-4 데모](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/questions.py#L74-L82) | 둘 다 [`repo.log()`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95), [`shortest_path()`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L114), [`ancestors()`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L57-L72)를 호출합니다. 데모는 결과를 짧은 번호로 표시하고 탐색은 실제 구현에 맡깁니다. |
| PATH와 ANCESTORS 사이 | [`self.get(start)`, `self.get(target)`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L84)과 [`self.get(commit_hash)`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L59) | 없는 ID가 들어오면 두 명령 모두 [`get()`에서 `Unknown commit` 오류](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)를 냅니다. 기본 LOG는 입력받는 ID가 없어 이 검사가 필요 없습니다. |
| PATH 내부의 두 단계 | [94행](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L92-L97)과 [107행](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L109)의 `for neighbor in self._neighbors(current)` | [어디로 한 번에 이동할 수 있는지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)를 한 곳에 정의합니다. 거리를 잴 때 허용한 이동을 경로를 복원할 때도 그대로 사용할 수 있습니다. |

**왜 ANCESTORS에도 `_neighbors()`를 쓰지 않나요?** 1에서 2와 3이 갈라졌다고 가정합니다. PATH는 2에서 1을 거쳐 3으로 가야 합니다. 같은 규칙으로 2의 조상을 찾으면 형제인 3까지 포함됩니다. 그래서 [ANCESTORS는 같은 커밋의 `parents`만 읽습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L72). 이렇게 하면 연결 정보는 공유하면서도 조상의 범위를 정확히 지킬 수 있습니다.

**세 명령이 함께 읽는 연결 정보는 어떻게 만드나요?**

**부모는 커밋을 만들 때 이미 정해져 있지만, 자식은 나중에 새 커밋이 생길 때마다 늘어납니다.** 그래서 [부모 해시는 커밋 안에 변경할 수 없는 튜플로 보관](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)하고 [자식 해시는 그래프의 별도 리스트로 관리합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16).

<details>
<summary>코드 보기 · 커밋에 고정하는 다섯 값 · models.py 13–22행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)

```python
@dataclass(frozen=True)
class Commit:
    """커밋 하나의 기록. frozen=True로 생성 후 필드 재할당을 막는다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    # 부모 해시를 생성 당시 순서로 보관한다. 루트는 (), 병합은 (현재, 상대)다.
    parents: tuple[str, ...]
```

</details>

예를 들어 1에서 2와 3이 차례로 갈라지면 [그래프가 1의 자식 목록에 2와 3을 추가합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L36). 기존 커밋 1의 내용은 그대로입니다. 부모를 찾을 때는 커밋의 parents를 읽고 자식을 찾을 때는 그래프의 children을 읽으므로, 자식 하나를 찾자고 모든 커밋을 다시 검사할 필요가 없습니다.

<details>
<summary>코드 보기 · 새 커밋의 부모를 읽어 자식 목록을 갱신 · graph.py 29–36행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L36)

```python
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

**기본 LOG**는 [각 커밋이 기다리는 부모 수를 세고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46) [부모 하나를 출력할 때 그 자식들의 남은 수를 1씩 줄입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 4가 2와 3을 병합한 기록이면 둘 다 출력해야 4가 나옵니다. [날짜순과 작성자순 옵션](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)은 각각 시각과 이름으로 정렬합니다.

<details>
<summary>코드 보기 · 기본 LOG가 자식 목록을 읽는 이유 · graph.py 48–55행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55)

```python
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

**PATH**는 2에서 부모 1로 올라갔다가 자식 3으로 내려갈 수 있어야 하므로 [부모와 자식을 모두 이웃으로 봅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79). [목적지에서 거리를 계산할 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)와 [출발점에서 경로를 복원할 때](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L114) 같은 `_neighbors` 함수를 호출해 두 단계의 이동 규칙을 일치시킵니다.

<details>
<summary>코드 보기 · PATH가 두 단계에서 공통으로 쓰는 이웃 함수 · graph.py 74–79행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)

```python
def _neighbors(self, commit_hash: str) -> Iterator[str]:
    """PATH에서는 연결을 양쪽으로 걸을 수 있다. 부모 다음에 자식을 하나씩 건넨다."""
    for parent in self.commits[commit_hash].parents:
        yield parent
    for child in self.children[commit_hash]:
        yield child
```

</details>

**ANCESTORS**는 [부모만 따라가고 이미 본 해시는 다시 넣지 않습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L66-L70). [시작 커밋도 결과에서 제외합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L71-L72).

<details>
<summary>코드 보기 · ANCESTORS가 자식까지 따라가지 않는 이유 · graph.py 63–72행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L72)

```python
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

공유하는 것은 커밋과 연결 정보입니다. [남은 부모 수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46), [방문 집합](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L59-L62), [거리 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L88-L91)는 호출할 때마다 새로 만듭니다. 그래프가 계산한 결과에 [CLI가 Path, No path, No ancestors 같은 문구를 붙이므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L129) 알고리즘과 출력 형식을 따로 검증할 수 있습니다.

<details>
<summary>코드 보기 · 탐색 결과와 화면 표시의 분리 · cli.py 116–129행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L129)

```python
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
```

</details>

**같은 그래프에서 세 명령의 결과 읽기**

화살표는 부모에서 자식으로 향합니다. 1에서 2와 3이 갈라지고, main의 3에 feature의 2를 병합했습니다. [현재 브랜치의 끝을 먼저 기록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86)하므로 4의 부모 순서는 3, 2입니다.

```text
       2
     ↗   ↘
    1     4
     ↘   ↗
       3
```

| 입력 | 결과와 해석 |
|---|---|
| [`LOG`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L106-L114) | 1, 2, 3, 4 순으로 [해시, 작성자, 시각, 메시지를 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55)합니다. 기본 LOG는 [모든 루트에서 시작](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46)하므로 다른 브랜치의 기록도 포함합니다. |
| [`PATH 00000002 00000003`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L122) | 2→1→3과 2→4→3은 모두 두 번 이동합니다. [사전순으로 앞서는 1을 골라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L114) 2→1→3이 나옵니다. 출발점과 목적지를 모두 포함합니다. |
| [`ANCESTORS 00000004`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L124-L129) | [첫 부모 3을 먼저 따라가서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L72) 3, 1, 2가 나옵니다. 1은 두 갈래의 공통 조상이지만 한 번만 나오고 4는 제외됩니다. |

**LOG에서 2 다음에 3이 나오면 직접 연결됐다는 뜻인가요?** 2와 3은 부모가 같은 형제입니다. 두 커밋이 로그에 연달아 나와도 둘 사이에 직접 간선은 없습니다. 아래 데모에서 쉼표는 출력 순서, 화살표는 실제 이동을 뜻합니다.

**왜 커밋 객체가 부모와 자식을 모두 갖지 않나요?**

| 설계 | 1에 자식 3이 추가되면 | 장점과 비용 |
|---|---|---|
| 커밋 안에 부모와 자식을 모두 저장 | 기존 1의 자식 목록을 수정하거나 1을 새 객체로 교체합니다. | 양쪽을 바로 찾을 수 있습니다. 다만 생성 당시의 기록과 이후에 달라지는 정보를 한 객체에서 관리해야 합니다. |
| 커밋에 부모만 저장하고 자식 목록 생략 | 3에 부모 1만 기록합니다. | 저장할 연결이 줄지만 1의 자식을 모두 찾으려면 모든 커밋의 부모를 검사해야 합니다. |
| [현재 방식](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L36) | 3에 부모 1을 기록하고 그래프의 `children[1]`에 3을 추가합니다. | 기존 1을 수정하지 않고 양쪽을 조회합니다. 대신 저장할 때 두 방향의 연결을 일치시켜야 합니다. |

**frozen=True라면 내부 리스트도 못 바꾸나요?** 필드를 다른 값으로 다시 지정하는 것은 막지만, 가변 리스트를 넣었다면 그 안의 `append()`까지 막지는 않습니다. 그래서 [부모는 문자열 튜플](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)로 고정하고 [자식은 그래프가 가진 리스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)에 둡니다. 자식 목록의 위치와 순환 방지는 별개의 문제입니다. 순환을 막는 근거는 [기존 커밋만 부모로 허용](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)하고 생성한 뒤 부모를 바꾸지 않는다는 점입니다.

**비용은 어떻게 달라지나요?** 커밋이 V개, 연결이 E개, 특정 커밋의 자식이 k개라면 부모만 저장한 구조에서 자식을 모두 찾는 비용은 최악 O(V+E)입니다. [현재 딕셔너리에서 목록을 찾는 비용은 평균 O(1)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L14-L16)이고 [그 안의 자식을 확인하는 비용은 O(k)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)입니다. 커밋이 1만 개라도 자식이 둘이면 목록을 찾은 뒤 두 해시만 읽습니다. 대신 [각 커밋의 목록과 연결마다 한 개씩 추가한 자식 해시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L32-L36)에 O(V+E) 공간을 사용합니다.

[그래프 결과를 직접 검증하는 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)와 [CLI 출력 검증](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L72)을 따로 확인할 수 있습니다.

**2-4 데모 실행과 실제 화면**

```powershell
python demo.py 2-4
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 2-4  같은 이력에서 LOG, PATH, ANCESTORS 비교 ===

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
```

</details>

```text
mini-git> log
commit 00000001 (Alice Kim, 2026-12-17 12:30:16.437971+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:16.437971+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-17 12:30:16.438970+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:16.438970+00:00)
Merge branch 'feature'

mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003

mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 2-4 --explain
```

```text
=== 2-4  같은 그래프에서 무엇을 다르게 읽는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  2의 부모=1  자식=4
  LOG          부모부터 전체 출력   1, 2, 3, 4
  PATH 2 3     부모와 자식 양쪽     2 → 1 → 3
  ANCESTORS 4  부모만 따라가기      3, 1, 2
  확인  쉼표는 출력 순서입니다. 화살표만 실제 이동이며 2와 3은 형제입니다.
```

</details>

**함수 직접 호출 결과**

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

<a id="q2-5"></a>

### 2-5. docstring과 주석은 어떤 기준으로 작성했는가?

> **발표 답변** — **함수를 쓰는 사람이 알아야 할 동작은 docstring에, 수정하는 사람이 지켜야 할 이유는 주석에 적습니다.** 예를 들어 [경로가 없으면 None을 반환한다는 규칙](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82)은 호출자가 알아야 합니다. 반면 [스택에 부모를 거꾸로 넣는 이유](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L66-L70)는 방문 순서를 유지하려는 구현상의 선택이므로 해당 반복문 위에 씁니다. 변수명과 코드만 읽어도 알 수 있는 대입 과정은 설명을 반복하지 않습니다.

**코드로 확인하기**

**그 설명이 필요한 사람이 누구인지, 언제 필요한지**로 구분했습니다. 함수를 호출하기 전에 알아야 할 목적과 결과는 **docstring**에, 구현을 읽을 때 알아야 할 선택 이유와 지켜야 할 조건은 **주석**에 적습니다. 예를 들어 [shortest_path의 docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82)은 최단 경로가 여럿이면 사전순으로 첫 경로를 고르고, 연결이 없으면 None을 반환한다고 알려 줍니다. 호출자는 내부 탐색 과정을 몰라도 이 두 규칙을 알아야 결과를 올바르게 사용할 수 있습니다.

<details>
<summary>코드 보기 · 함수 첫 줄에서 사용자가 알 수 있는 것 · graph.py 81–86행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L86)

```python
def shortest_path(self, start: str, target: str) -> list[str] | None:
    """가장 짧은 경로 중 사전순으로 첫 경로를 반환한다. 연결이 없으면 None이다."""
    self.get(start)
    self.get(target)
    if start == target:
        return [start]
```

</details>

**클래스 설명에는 무엇을 맡고 어떤 상태를 보장하는지** 적습니다. [Commit의 docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L15)은 커밋 한 건을 표현하며 생성 후 필드를 다시 지정하지 못한다는 점을 설명합니다. 반면 [부모 필드 옆 주석](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L21-L22)에는 루트의 부모는 빈 튜플이고 병합 시 현재 브랜치가 먼저라는 순서 규칙을 남겼습니다. `tuple[str, ...]`이라는 자료형만 봐서는 어느 쪽이 첫 부모인지 알 수 없기 때문입니다.

<details>
<summary>코드 보기 · 클래스가 보장하는 성질과 부모 필드의 순서 · models.py 13–22행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)

```python
@dataclass(frozen=True)
class Commit:
    """커밋 하나의 기록. frozen=True로 생성 후 필드 재할당을 막는다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    # 부모 해시를 생성 당시 순서로 보관한다. 루트는 (), 병합은 (현재, 상대)다.
    parents: tuple[str, ...]
```

</details>

**코드만 읽어서는 이유가 드러나지 않거나, 한 줄을 바꾸면 결과가 달라지는 곳**에 주석을 답니다. [ANCESTORS에서 부모를 거꾸로 넣는 이유](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L66-L70)가 예입니다. 스택은 마지막에 넣은 항목을 먼저 꺼냅니다. 4의 부모가 3, 2일 때 2를 먼저 넣어야 3이 먼저 나옵니다. 거꾸로 넣는 동작을 지워도 조상 집합은 같을 수 있지만 방문 순서가 달라집니다.

<details>
<summary>코드 보기 · 왜 부모 목록을 역순으로 넣는지 설명하는 주석 · graph.py 63–70행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L63-L70)

```python
while stack:
    current = stack.pop()
    order.append(current)
    # 스택은 마지막에 넣은 것을 먼저 꺼낸다. 첫 부모가 먼저 나오도록 거꾸로 넣는다.
    for parent in reversed(self.commits[current].parents):
        if parent not in visited:
            visited.add(parent)
            stack.append(parent)
```

</details>

**코드가 이미 보여 주는 사실은 반복하지 않습니다.** 예를 들어 [병합 정렬의 비교식](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) 옆에 “왼쪽과 오른쪽을 비교한다”라고 써도 새 정보가 없습니다. 실제 주석은 같은 키에서 왼쪽을 먼저 골라야 입력 순서가 유지된다고 설명합니다. 이 이유를 알면 `<=`를 `<`로 바꾸는 순간 동률 처리가 달라진다는 점을 판단할 수 있습니다.

<details>
<summary>코드 보기 · 어떤 비교 조건을 바꾸면 안정성이 깨지는지 · sorting.py 31–37행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37)

```python
else:
    # 키가 같을 때 왼쪽을 먼저 택해야 원래 순서가 유지된다.
    take_left = key(source[left]) <= key(source[right])

if take_left:
    destination[position] = source[left]
    left += 1
```

</details>

**어떤 문장을 어디에 쓸지 결정하는 기준**

docstring은 모듈·클래스·함수의 첫 문장으로 두는 설명 문자열입니다. 파이썬에서 `__doc__`로 읽을 수 있습니다. 주석은 `#` 뒤에 쓰며 설명할 코드 가까이에 둡니다. 함수의 타입 표기와 실제 설명에 어떤 정보가 있는지도 구분합니다.

| 작성 전 질문 | 작성 위치 | 이 과제에서 확인할 예 |
|---|---|---|
| 이 파일이나 클래스의 역할을 한 문장으로 말할 수 있나? | 모듈·클래스 docstring | [graph.py와 CommitGraph](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L1-L12)는 커밋 관계 저장과 탐색을 맡습니다. |
| 호출자가 어떤 값을 넘기고 무엇을 돌려받는지 알아야 하나? | 함수 선언과 docstring | [shortest_path](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82)의 선언에는 시작·목적지 해시와 반환 자료형이, 설명에는 동률 규칙과 연결이 없을 때의 의미가 있습니다. |
| 같은 자료형의 값이라도 순서나 의미를 잘못 해석할 수 있나? | 필드 또는 해당 단계의 주석 | [distance](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L88-L97)는 목적지까지의 거리와 이미 방문했는지 여부를 함께 나타냅니다. |
| 한 줄을 단순화했을 때 깨지는 조건이 있나? | 해당 조건 바로 위의 주석 | [삽입 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58)은 같은 키를 밀지 않아야 기존 순서를 보존합니다. |
| 변수명과 대입식만 읽어도 같은 설명이 되는가? | 반복 설명 생략 | [current_branch에 name을 대입하는 줄](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L50-L52)을 그대로 읽어 주는 주석은 생략했습니다. |

**실제 작성 범위와 보완할 점**

모든 함수에 매개변수·반환값·예외 목록을 빠짐없이 적었다고 답하면 실제 코드와 다릅니다. [shortest_path](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L86)를 예로 들면 다음과 같습니다.

| 호출 상황 | 실제 결과 | 근거가 있는 위치 |
|---|---|---|
| 연결된 두 해시 | 해시 목록. 동률이면 사전순 첫 경로 | [함수 선언과 docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L81-L82) |
| 유효한 두 해시가 서로 단절 | `None` | [docstring](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L82)과 [반환 분기](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L98-L99) |
| 등록된 같은 해시를 두 번 지정 | 해당 해시만 담은 목록 | [구현의 동일 지점 분기](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L86) |
| 존재하지 않는 해시를 지정 | `CommandError` 발생 | [존재 확인 호출](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L83-L84)과 [get의 예외 처리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21) |

마지막 두 조건은 현재 함수 설명에 명시돼 있지 않습니다. 설명을 보강한다면 “두 해시가 같고 등록돼 있으면 그 해시 하나를 반환한다. 어느 한쪽이라도 미등록이면 CommandError가 발생한다”를 추가하겠습니다. 이렇게 하면 **경로가 없는 정상 결과**와 **입력 자체가 잘못된 오류**를 호출 전에 구분할 수 있습니다.

**검토 기준**은 설명을 읽고 예상한 결과가 실제 동작과 일치하는지입니다. 아래 데모의 첫 줄은 함수의 `__doc__`에서 읽은 문구입니다. 이어지는 네 사례는 함수를 직접 호출한 결과입니다. [CLI가 붙이는 출력 문구](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L116-L129)와 함수의 반환값을 구분해서 읽습니다.

**2-5 데모 실행과 실제 화면**

```powershell
python demo.py 2-5
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 2-5  경로 없음, 자기 경로, 조상 없음, 잘못된 ID ===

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
```

</details>

```text
mini-git> switch island
Switched to branch: island

mini-git> commit "Independent root"
[island 00000005] Independent root

mini-git> path 00000001 00000005
No path

mini-git> path 00000001 00000001
Path: 00000001

mini-git> ancestors 00000001
No ancestors

mini-git> path 00000001 deadbeef
Unknown commit: deadbeef

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 2-5 --explain
```

```text
=== 2-5  함수의 반환값과 예외는 어떻게 다른가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  함수 설명   가장 짧은 경로 중 사전순으로 첫 경로를 반환한다. 연결이 없으면 None이다.
  단절 1→5    None
  자기 1→1    ['00000001']
  1의 조상    []
  미등록      CommandError Unknown commit: deadbeef
  확인  None, 한 원소 목록, 빈 목록, 예외를 구분하세요.
```

</details>

**함수 직접 호출 결과**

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

<a id="q3-1"></a>

### 3-1. 커밋 그래프는 왜 DAG여야 하며 순환이 생기면 어떻게 되는가?

> **발표 답변** — **커밋의 부모는 자식보다 먼저 존재해야 하므로 커밋 이력에는 순환이 없어야 합니다.** 부모 관계에 방향이 있고 그 방향을 따라 자기 자신으로 돌아올 수 없는 그래프를 DAG라고 합니다. A와 B가 서로의 부모라면 A가 B보다 먼저이면서 동시에 B가 A보다 먼저여야 합니다. 이 순서는 만들 수 없습니다. 그래서 [이미 등록된 커밋만 부모로 허용](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)하고 [생성 후 부모를 고정합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22). 이미 순환이 생긴 그래프를 [기본 LOG에 넘기면](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55) 순환에 속한 커밋과 그 자손은 끝까지 부모를 기다려 출력되지 않습니다. 현재 LOG는 순환 오류를 별도로 내지 않습니다.

**코드로 확인하기**

**① 등록할 때 먼저 확인합니다.** 새 ID X가 자기 자신을 부모로 지정하면 [X를 저장하기 전에 X부터 조회](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)합니다. 아직 X가 없으므로 [CommandError가 발생](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L18-L21)하고 X는 등록되지 않습니다.

<details>
<summary>코드 보기 · 부모가 먼저 존재해야 하는 이유 · graph.py 29–36행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L36)

```python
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


**② 등록한 뒤에도 부모를 바꿀 수 없습니다.** [frozen=True는 부모 필드의 재할당을 막고 튜플은 원소 변경을 막습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22). 4가 3과 2를 병합해 생겼다면 두 부모 모두 4보다 먼저 등록됐습니다. 어느 부모를 선택해도 생성 순서가 계속 작아지므로 출발점인 4로 돌아올 수 없습니다.

<details>
<summary>코드 보기 · 등록 후 부모를 바꾸지 못하게 하는 두 장치 · models.py 13–22행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L13-L22)

```python
@dataclass(frozen=True)
class Commit:
    """커밋 하나의 기록. frozen=True로 생성 후 필드 재할당을 막는다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    # 부모 해시를 생성 당시 순서로 보관한다. 루트는 (), 병합은 (현재, 상대)다.
    parents: tuple[str, ...]
```

</details>


**③ 이미 순환이 있다면 일부 로그가 빠집니다.** 부모에서 자식으로 화살표를 그려 A → B → C → B이고 C → D도 있다고 가정합니다. [남은 부모 수가 0인 A만 처리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55)한 뒤 B는 C를, C는 B를, D는 C를 기다립니다. 큐가 비면 반복문이 끝나므로 무한 반복하지 않습니다. D는 순환 밖에 있지만 부모 C가 나오지 않아 함께 빠집니다.

<details>
<summary>코드 보기 · 순환이 생겼을 때 로그가 멈추는 지점 · graph.py 40–55행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55)

```python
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

**3-1 데모 실행과 실제 화면**

```powershell
python demo.py 3-1
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 3-1  병합 커밋에서 루트까지의 조상 관계 ===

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
```

</details>

```text
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002

mini-git> ancestors 00000003
Ancestors: 00000001

mini-git> ancestors 00000002
Ancestors: 00000001

mini-git> ancestors 00000001
No ancestors

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 3-1 --explain
```

```text
=== 3-1  순환을 어떻게 예방하는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  부모 따라가기   4 → 3 → 1
  부모 따라가기   4 → 2 → 1
  X의 부모를 X로 등록 시도 → CommandError Unknown commit: X
  거부 후 X가 그래프에 있는가? False
  확인  자기 참조는 새 커밋을 넣기 전 부모 조회에서 막힙니다.
```

</details>

**정상적인 병합과 순환의 차이**

| 부모를 따라가는 경로 | 판정 | 이유 |
|---|---|---|
| 4→3→1 또는 4→2→1 | 정상 병합 | 두 길이 1에서 만나지만, 1은 부모가 없어 멈춥니다. |
| B→C→B | 순환 | 부모 방향만 따라가도 시작한 B로 되돌아옵니다. |

[PATH는 부모와 자식을 모두 이웃으로 보기 때문에](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 1→2→4→3→1처럼 왕복할 수 있습니다. DAG 여부를 판단할 때는 방향을 섞지 않습니다. 생성 시각도 판단 기준이 아닙니다. [부모가 이미 등록됐는지](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L29-L32)가 기준입니다.

**왜 데모에서는 오류가 나는데 순환이 있는 로그에서는 오류가 안 나나요?** 데모는 잘못된 연결을 **추가하려는 순간**을 보여 줍니다. [자기 참조 거부 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L151-L153)도 등록이 실패하고 새 ID가 남지 않는지 확인합니다. 반면 위의 A·B·C·D 예시는 검사 절차를 우회해 **이미 잘못된 그래프가 주어진 경우**입니다. 검출 기능을 추가한다면 [큐를 다 처리한 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55) 출력 건수를 전체 커밋 수와 비교하겠습니다. 예시에서는 4개 중 1개만 출력되므로 순환이 있음을 알 수 있습니다. 이 건수 비교는 개선안입니다.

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

**함수 직접 호출 결과**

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

<a id="q3-2"></a>

### 3-2. LOG의 부모 우선 순서를 어떻게 보장하는가?

> **발표 답변** — [Kahn 위상 정렬은 각 커밋이 아직 기다리는 부모 수를 세어 0인 커밋만 큐에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L46). [부모 하나를 꺼낼 때마다 그 자식들의 수를 1씩 줄입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 부모가 둘인 4는 2→1→0이 되어야 큐에 들어가므로 두 부모보다 먼저 나올 수 없습니다. 각 커밋을 한 번 꺼내고 각 연결을 한 번 처리해 시간은 O(V+E)입니다.

**코드로 확인하기**

위상 정렬은 부모가 항상 자식보다 앞에 오도록 순서를 정하는 방법입니다. Kahn 방식은 부모→자식 방향으로 들어오는 간선 수인 **진입차수**를 셉니다. [각 커밋의 부모 수로 시작하고 0인 루트만 먼저 큐에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46).

<details>
<summary>코드 보기 · 진입차수를 부모 수로 세는 이유 · graph.py 40–46행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46)

```python
# remaining은 아직 출력하지 않은 부모 수(진입차수)다.
remaining = {}
ready = deque()
for commit_hash, commit in self.commits.items():
    remaining[commit_hash] = len(commit.parents)
    if remaining[commit_hash] == 0:
        ready.append(commit_hash)
```

</details>

큐는 먼저 들어온 항목부터 꺼내는 대기열입니다. [한 커밋을 출력하면 그 자식들의 남은 부모 수를 1씩 줄이고 0이 된 자식만 뒤에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55). 4의 부모가 2와 3이면 2를 출력한 뒤에도 1이 남습니다. 3까지 출력해야 4가 큐에 들어갑니다.

<details>
<summary>코드 보기 · 부모가 두 개일 때 2에서 1을 거쳐 0으로 · graph.py 48–55행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L55)

```python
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

서로 선후 관계가 없는 2와 3은 어느 쪽이 먼저 나와도 위상 정렬 조건을 지킵니다. 이 구현은 [자식을 등록한 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L35-L36)와 [큐에 들어온 순서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L43-L50)를 따릅니다. 시스템 시계가 뒤로 가도 부모 수는 변하지 않으므로 [날짜 정렬과 달리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95) 기본 로그의 선후 관계는 유지됩니다.

<details>
<summary>코드 보기 · 여러 커밋이 동시에 준비됐을 때 · graph.py 43–50행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L43-L50)

```python
for commit_hash, commit in self.commits.items():
    remaining[commit_hash] = len(commit.parents)
    if remaining[commit_hash] == 0:
        ready.append(commit_hash)
# 큐는 먼저 들어온 순서대로 처리한다. yield는 한 건을 건네고 잠시 멈춘다.
while ready:
    commit_hash = ready.popleft()
    yield self.commits[commit_hash]
```

</details>

[각 커밋을 한 번씩 꺼내고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L48-L50) [해당 커밋의 자식 목록만 확인합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55). 정점이 V개, 간선이 E개라면 안쪽 반복 횟수의 합은 E입니다. 따라서 시간은 O(V+E), [남은 수를 저장하는 표와 큐](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46)의 추가 공간은 O(V)입니다.

<details>
<summary>코드 보기 · 반복문이 중첩돼도 간선 전체를 한 번만 보는 이유 · graph.py 51–55행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L51-L55)

```python
for child in self.children[commit_hash]:
    # 부모가 둘이면 2 → 1 → 0이 되어야 자식 차례가 온다.
    remaining[child] -= 1
    if remaining[child] == 0:
        ready.append(child)
```

</details>

**3-2 데모 실행과 실제 화면**

```powershell
python demo.py 3-2
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 3-2  연속 병합 후 부모 우선 출력 ===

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
```

</details>

```text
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
commit 00000001 (Alice Kim, 2026-12-17 12:30:16.843791+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:16.843791+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-17 12:30:16.843791+00:00)
Add payment feature
commit 00000005 (Ada Lee, 2026-12-17 12:30:16.843791+00:00)
Update login
commit 00000004 (Ada Lee, 2026-12-17 12:30:16.843791+00:00)
Merge branch 'feature'
commit 00000006 (Ada Lee, 2026-12-17 12:30:16.843791+00:00)
Merge branch 'feature'

mini-git> ancestors 00000006
Ancestors: 00000004, 00000003, 00000001, 00000002, 00000005

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 3-2 --explain
```

```text
=== 3-2  왜 5가 4보다 먼저 나오는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  5의 부모는 2, 6의 부모는 4와 5입니다.
  LOG에서 재구성한 대기열  (왼쪽부터 출력)
  1 출력  |  대기 [2, 3]  |  2번 1→0,  3번 1→0
  2 출력  |  대기 [3, 5]  |  4번 2→1,  5번 1→0
  3 출력  |  대기 [5, 4]  |  4번 1→0
  5 출력  |  대기 [4]  |  6번 2→1
  4 출력  |  대기 [6]  |  6번 1→0
  6 출력  |  대기 []  |  끝
  확인  2를 꺼내면 5는 준비되고 4는 3을 기다립니다.
```

</details>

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

**함수 직접 호출 결과**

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

<a id="q3-3"></a>

### 3-3. PATH에서 BFS를 쓰고 연결을 무방향으로 보는 이유는?

> **발표 답변** — 연결 한 개를 건너는 비용이 모두 1이므로 [가까운 정점부터 방문하는 BFS에서 처음 기록한 거리가 최단 거리입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97). 형제 2에서 3으로 가려면 부모 1로 올라갔다가 자식 3으로 내려가야 하므로 [양쪽 이동을 허용합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79). 목적지부터 거리를 구한 뒤 [출발점에서 거리가 1씩 줄어드는 이웃 중 사전순으로 가장 앞선 것을 골라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L114) 길이와 동률 조건을 모두 지킵니다.

**코드로 확인하기**

커밋의 방향은 누가 누구의 부모인지 기록합니다. PATH가 묻는 것은 두 커밋 사이의 최소 이동 횟수입니다. 예를 들어 형제 2에서 3으로 가려면 2에서 부모 1로 올라간 뒤 1에서 자식 3으로 내려갑니다. 그래서 [PATH에서는 부모와 자식을 모두 이웃으로 읽습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79).

<details>
<summary>코드 보기 · 부모와 자식을 모두 허용해야 하는 경로 · graph.py 74–79행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)

```python
def _neighbors(self, commit_hash: str) -> Iterator[str]:
    """PATH에서는 연결을 양쪽으로 걸을 수 있다. 부모 다음에 자식을 하나씩 건넨다."""
    for parent in self.commits[commit_hash].parents:
        yield parent
    for child in self.children[commit_hash]:
        yield child
```

</details>

너비 우선 탐색인 BFS는 큐를 사용해 한 걸음 거리부터 차례로 방문합니다. [연결 하나를 건널 때마다 거리에 1을 더하므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97) 처음 도착한 거리가 최소입니다. [이미 거리 표에 있는 정점은 다시 넣지 않아](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L95-L97) 2와 1을 계속 오가지 않습니다. 깊이 우선 탐색은 긴 길의 끝에 먼저 닿을 수 있어 첫 발견만으로 최단임을 판단할 수 없습니다.

<details>
<summary>코드 보기 · 너비 우선 탐색과 무한 반복 방지 · graph.py 90–97행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)

```python
distance = {target: 0}
queue = deque([target])
while queue:
    current = queue.popleft()
    for neighbor in self._neighbors(current):
        if neighbor not in distance:
            distance[neighbor] = distance[current] + 1
            queue.append(neighbor)
```

</details>

[목적지 4에서 BFS를 한 번 실행](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)하면 1의 거리는 2, 2와 3의 거리는 각각 1입니다. 출발점 1에서 [남은 거리가 1 줄어드는 이웃을 골라](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L109) [사전순으로 작은 2를 선택합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113). 다음 갈림길에서도 같은 규칙을 반복하므로 모든 경로를 만들어 비교할 필요가 없습니다.

<details>
<summary>코드 보기 · 사전순 비교 전에 최단 거리부터 확인 · graph.py 101–114행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)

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

**3-3 데모 실행과 실제 화면**

```powershell
python demo.py 3-3
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 3-3  같은 길이의 경로 중 선택 ===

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
```

</details>

```text
mini-git> path 00000004 00000001
Path: 00000004 -> 00000002 -> 00000001

mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 3-3 --explain
```

```text
=== 3-3  가장 먼저 발견한 이웃을 고르는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  4의 이웃을 읽는 순서   3, 2
  4까지 최소 이동 횟수   1번=2  2번=1  3번=1  4번=0
  1의 다음 후보별 경로
    1 → 2 → 4  (2회)
    1 → 3 → 4  (2회)
  실제 선택   1 → 2 → 4
  형제 2→3    2 → 1 → 3
  확인  거리부터 비교하고 동률일 때 사전순으로 고릅니다.
```

</details>

**용어 풀이**

BFS(Breadth-First Search, 너비 우선 탐색)는 기준점에서 0번, 1번, 2번 이동해 닿는 정점 순서로 탐색합니다. 무방향 간선은 연결된 두 끝 중 어느 쪽에서든 건널 수 있는 관계입니다.

**예제에 적용하기** — 명세의 거리는 부모 연결을 몇 번 거치는지이며 [모든 간선 비용이 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L96)입니다. [부모와 자식을 모두 이웃으로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 보면 형제 커밋도 공통 부모를 거쳐 이동할 수 있습니다. BFS는 거리별로 정점을 방문하므로 [최초 방문 거리](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)가 최단 거리입니다.

**첫 방문이 왜 최단 거리인가요?** [큐의 맨 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)에 새 이웃을 넣으면 거리 1인 정점들이 거리 2인 정점들보다 먼저 처리됩니다. 더 짧은 길이 있었다면 그 길에서 바로 앞 정점이 먼저 처리돼 이미 발견됐어야 합니다. 이 논리는 [모든 이동 비용이 1](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L96)이라는 가정에 의존합니다.

**동률 처리.** [목적지에서 거리를 구한 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97) 출발점부터 [거리를 1 줄이는 이웃](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L109)만 고릅니다. 이 중 [해시 조각이 가장 작은 쪽](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L113)을 택하면 처음 달라지는 자리에서 전체 경로 문자열도 가장 작습니다. 연결 성분 크기에 대해 [시간 O(V+E)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L114), 추가 공간 O(V)입니다.

**더 살펴볼 점** — 목적지 4로부터 계산한 [거리 표](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)는 `{4: 0, 3: 1, 2: 1, 1: 2}`입니다. 3이 먼저 발견되어도 [1에서 복원](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L105-L113)할 때 거리 1인 이웃 전체를 다시 비교하므로 2를 고릅니다. 매번 거리가 정확히 1씩 줄어드는 것이 최단성의 근거이고, 첫 차이에서 작은 조각을 택하는 것이 [사전순의 근거](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L171-L183)입니다. [사전순 정답 대조 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)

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

**PowerShell 시연** — `python demo.py 1-4 --raw`를 실행하면 다음 결과를 확인할 수 있습니다. 제안한 방식은 설계 비교용이며 두 방식의 실행 시간을 실측하지 않았습니다.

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

**함수 직접 호출 결과**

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

<a id="q3-4"></a>

### 3-4. 직접 구현한 정렬의 평균·최악 복잡도와 안정성은?

> **발표 답변** — [병합 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L43)은 매 단계 n개를 약 log₂n단계에 걸쳐 처리해 평균·최악 O(n log n)입니다. [삽입 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L49-L59)은 원소마다 앞의 값을 밀 수 있어 평균·최악 O(n²), 이미 정렬됐을 때 O(n)입니다. **안정 정렬은 비교 기준인 키가 같은 항목끼리 입력 순서를 유지하고, 불안정 정렬은 그 순서를 보장하지 않습니다.** 이 프로젝트의 두 구현은 모두 안정적입니다. 병합은 [같으면 왼쪽을 먼저 선택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37)하고 삽입은 [더 큰 값만 이동](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58)하기 때문입니다.

<a id="sorting-guide"></a>

#### 정렬 알고리즘 한눈에 비교하기

**먼저 구분할 세 가지 기준**

- **안정성**은 같은 키를 가진 두 항목의 상대 순서를 지키는 성질입니다. 작성자 A의 커밋이 2번, 3번 순으로 들어왔다면 이름만 비교해도 2번이 앞에 남아야 안정적입니다. 불안정 정렬에서도 순서가 유지되는 입력은 있습니다.
- **시간복잡도**는 입력이 커질 때 비교·이동 등 작업량이 얼마나 늘어나는지 나타냅니다. 최선과 최악은 크기가 같은 입력 중 가장 적게, 가장 많이 일하는 경우입니다. 평균은 여기서 서로 다른 키가 무작위 순서로 들어온 경우를 기준으로 합니다.
- **추가 공간**은 입력 외에 쓰는 메모리입니다. 아래 표에서는 새로 만든 결과 목록과 재귀 호출에 필요한 공간도 셉니다. **제자리 정렬**은 원래 배열 안에서 원소 위치를 바꾸는 방식입니다. 원본을 보존하려고 복사하면 그만큼 공간이 더 듭니다.

`n`은 원소 수입니다. 키를 한 번 꺼내거나 비교하는 비용은 일정하다고 가정합니다. 아래는 **대표적인 구현 기준**이며 Mini Git에 직접 구현한 값 정렬은 첫 두 가지입니다.

| 알고리즘 | 안정성 | 최선 | 평균 | 최악 | 추가 공간 |
|---|---|---|---|---|---|
| [병합 정렬 · Merge](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L12-L44) | 안정 | O(n log n) | O(n log n) | O(n log n) | O(n) |
| [삽입 정렬 · Insertion](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L47-L59) | 안정 | O(n) | O(n²) | O(n²) | 여기서는 O(n), 제자리 구현은 O(1) |
| 버블 정렬 · Bubble | 안정 | O(n) | O(n²) | O(n²) | O(1) |
| 선택 정렬 · Selection | 불안정 | O(n²) | O(n²) | O(n²) | O(1) |
| 퀵 정렬 · Quick | 불안정 | O(n log n) | O(n log n) | O(n²) | 재귀 평균 O(log n), 최악 O(n) |
| 힙 정렬 · Heap | 불안정 | O(n log n) | O(n log n) | O(n log n) | O(1) |

**각 정렬은 무엇을 반복하나요?**

| 정렬 | 한 단계에서 하는 일 | 성능과 안정성을 결정하는 부분 |
|---|---|---|
| 병합 | 정렬된 두 구간의 맨 앞을 비교해 작은 항목부터 새 목록에 씁니다. | [같으면 왼쪽을 먼저 택합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L40). [현재 구현은 구간 폭을 1, 2, 4, …로 늘리며](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L17-L25) 이미 정렬된 입력도 끝까지 병합합니다. |
| 삽입 | 앞부분을 정렬된 상태로 유지하며 새 항목을 알맞은 위치에 끼웁니다. | [더 큰 값만 뒤로 밉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L49-L58). 작은 입력이나 제자리를 벗어난 원소가 적은 입력에 유리합니다. |
| 버블 | 붙어 있는 두 항목의 순서가 반대일 때만 교환합니다. 한 바퀴 돌면 가장 큰 값이 끝에 놓입니다. | 동률은 교환하지 않습니다. 한 바퀴 동안 교환이 없으면 종료하는 구현에서만 최선이 O(n)입니다. |
| 선택 | 남은 구간 전체에서 최솟값을 찾아 맨 앞과 교환합니다. | 이미 정렬돼도 최솟값을 매번 찾습니다. 교환은 최대 n−1번이지만 멀리 떨어진 항목을 바꿔 동률 순서가 깨질 수 있습니다. |
| 퀵 | 기준값인 피벗을 정해 작은 쪽과 큰 쪽으로 나눈 뒤 각 구간을 다시 정렬합니다. | 제자리 분할 중 먼 항목을 교환합니다. 매번 절반에 가깝게 나뉘면 빠르지만 매번 0개와 n−1개로 나뉘면 작업량이 제곱으로 늘어납니다. |
| 힙 | 가장 큰 값이 맨 위에 오도록 배열을 구성하고, 그 값을 끝으로 옮긴 뒤 남은 구간의 힙을 복구합니다. | 반복문으로 구현하면 추가 배열 없이 최악에도 O(n log n)입니다. 맨 위와 끝을 교환할 때 동률 순서가 바뀔 수 있습니다. |

**불안정 정렬은 어디서 순서가 뒤집히나요?** 선택 정렬에서 `[2번 A, 2번 B, 1번 C]`를 숫자만 보고 정렬해 봅니다. 최솟값인 C를 첫 항목 A와 교환하면 `[1번 C, 2번 B, 2번 A]`가 됩니다. 숫자는 오름차순인데 A와 B의 순서는 뒤집혔습니다. **같은 값끼리 직접 교환하지 않아도** 한 항목이 다른 항목을 뛰어넘으면 이런 일이 생깁니다.

<details>
<summary>심화 · 계수 정렬과 기수 정렬은 어떻게 O(n log n)보다 빨라질 수 있나요?</summary>

두 방법은 키를 서로 비교하는 대신 키의 값이나 자릿수를 배열 위치로 사용합니다. 아래는 동률 순서를 유지하도록 결과 배열을 채우는 구현입니다.

| 정렬 | 안정성 | 최선·평균·최악 시간 | 추가 공간 | 유리한 조건 |
|---|---|---|---|---|
| 계수 정렬 · Counting | 안정 | O(n + k) | O(n + k) | 정수 키의 범위 k가 작을 때 |
| 기수 정렬 · Radix (LSD) | 각 자리 정렬이 안정적이면 안정 | O(d × (n + b)) | O(n + b) | 자릿수 d가 작고 자리마다 가능한 값의 수 b가 제한될 때 |

- **계수 정렬**은 값별 개수를 세고 누적 개수로 각 값의 위치를 정합니다. 0~100점은 k가 101이지만 0~10억이면 항목이 몇 개 없어도 큰 배열이 필요합니다.
- **기수 정렬**은 낮은 자리부터 차례로 정렬합니다. `[12, 11]`은 일의 자리에서 `[11, 12]`가 됩니다. 십의 자리는 둘 다 1이므로 앞서 만든 순서를 지켜야 합니다. 각 자리에서 안정 정렬을 쓰는 이유입니다.

</details>

#### 동료평가에서 이어질 질문

**왜 LOG에 병합 정렬을 썼나요?** [날짜순과 작성자순](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)은 같은 키일 때 등록 순서를 지키면서 입력 순서에 관계없이 O(n log n)에 처리할 수 있습니다. 대가는 [병합할 때 쓸 별도 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L12-L16)입니다. 예를 들어 원소 8개라면 1개짜리 구간을 2개, 4개, 8개짜리로 합치는 3단계를 거칩니다. 단계마다 8개를 쓰므로 총 24번 결과 칸에 씁니다. 비교 횟수는 입력에 따라 달라집니다.

**삽입 정렬도 안정적인데 왜 큰 로그에는 쓰지 않나요?** 역순 원소 8개라면 앞 원소를 총 1+2+…+7 = 28번 밀고, 1,000개라면 499,500번 밉니다. 반면 [측정 시간 5개의 중앙값](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L30-L34)을 구할 때는 목록 하나당 최대 10번만 밀면 됩니다. [성능 비교 자체](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L16-L28)에서는 두 정렬에 같은 난수 목록을 줍니다.

**위상 정렬도 안정·불안정으로 구분하나요?** [기본 LOG의 Kahn 위상 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55)은 부모가 먼저 나오는 순서를 찾습니다. 커밋 V개와 부모 연결 E개를 한 번씩 처리해 시간은 O(V + E), 기존 그래프 외에 남은 부모 수와 대기열에 O(V) 공간을 씁니다. 동시에 출력할 수 있는 커밋은 대기열에 먼저 들어온 순서로 꺼냅니다. 여기서 확인할 것은 부모 우선과 대기열 규칙입니다. [작성자순에서 같은 이름의 순서를 지키는 것만으로는 서로 다른 작성자 사이의 부모 우선을 보장할 수 없습니다.](#q4-3)

**코드로 확인하기**

정렬 키는 두 항목을 비교할 때 꺼내는 값입니다. [날짜순은 시각, 작성자순은 이름을 키로 써서 둘 다 병합 정렬합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95). [삽입 정렬은 성능 비교에 사용합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L20-L29). 안정 정렬은 작성자가 같은 3과 4처럼 키가 같은 항목끼리 원래 순서를 유지합니다.

<details>
<summary>코드 보기 · 정렬 키와 실제 사용처 · repository.py 88–95행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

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

병합 정렬은 [정렬된 이웃 구간 두 개를 합치고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L25) [매 단계 구간 폭을 두 배로 늘립니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L41-L43). 8개라면 1→2→4→8로 세 번 합치며 매 단계 8개를 씁니다. 따라서 평균·최악 모두 O(n log n)이고 [결과를 적을 배열](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L14-L16)에 O(n) 공간이 듭니다.

<details>
<summary>코드 보기 · 한 단계에서 모든 원소를 한 번씩 처리 · sorting.py 18–25행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L25)

```python
width = 1
while width < length:
    for start in range(0, length, 2 * width):
        middle = min(start + width, length)
        end = min(start + 2 * width, length)
        left = start
        right = middle
        for position in range(start, end):
```

</details>

왼쪽의 Kim과 오른쪽의 Kim은 서로 다른 커밋이어도 작성자 키는 같습니다. [비교 조건이 <=이므로 왼쪽 Kim이 먼저 들어갑니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37). 이를 <로 바꾸면 같은 경우 오른쪽이 먼저 들어가 입력 순서가 뒤집힐 수 있습니다.

<details>
<summary>코드 보기 · 병합에서 같은 키는 어느 쪽이 먼저인가 · sorting.py 27–40행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L27-L40)

```python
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
```

</details>

삽입 정렬은 [현재 값보다 큰 원소만 오른쪽으로 밀어](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L50-L58) 같은 키의 순서를 보존합니다. 이미 정렬된 경우 O(n), 역순이면 1+2+…+(n−1)번 이동해 O(n²)이고 무작위 입력에서도 평균 O(n²)입니다. 이동 자체는 O(1) 공간으로 되지만 [원본을 보존하는 복사본](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L49-L50)에 O(n)이 듭니다.

<details>
<summary>코드 보기 · 삽입에서 같은 키는 왜 밀지 않는가 · sorting.py 49–59행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L49-L59)

```python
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
```

</details>

**3-4 데모 실행과 실제 화면**

```powershell
python demo.py 3-4
```

```text
=== 3-4  작성자 정렬에서 같은 이름의 순서 ===

mini-git> init B
Initialized repository.
Current branch: main
Current user: B

mini-git> commit first
[main 00000001] first

mini-git> init A
Updated current user.
Current branch: main
Current user: A

mini-git> commit second
[main 00000002] second

mini-git> commit third
[main 00000003] third

mini-git> log
commit 00000001 (B, 2026-12-17 12:30:17.112766+00:00)
first
commit 00000002 (A, 2026-12-17 12:30:17.112766+00:00)
second
commit 00000003 (A, 2026-12-17 12:30:17.112766+00:00)
third

mini-git> log --sort-by=author
commit 00000002 (A, 2026-12-17 12:30:17.112766+00:00)
second
commit 00000003 (A, 2026-12-17 12:30:17.112766+00:00)
third
commit 00000001 (B, 2026-12-17 12:30:17.112766+00:00)
first

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 3-4 --explain
```

```text
=== 3-4  같은 정렬 키의 순서는 유지되는가? ===
  (정렬 키, 입력 순번)
  입력              [('B', 1), ('A', 2), ('A', 3)]
  merge_sort      [('A', 2), ('A', 3), ('B', 1)]
  insertion_sort  [('A', 2), ('A', 3), ('B', 1)]
  정렬 후 원본      [('B', 1), ('A', 2), ('A', 3)]
  확인  두 정렬에서 A의 순번 2, 3과 원본을 확인하세요.
```

</details>

**실제로 어디에 쓰나요?** [기본 `LOG`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L89-L90)는 부모부터 출력합니다. 날짜순과 작성자순은 [둘 다 병합 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95)을 호출합니다. `key`는 비교할 값을 꺼내는 함수입니다. 예를 들어 [`lambda commit: commit.author`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L95)는 커밋에서 작성자 이름만 꺼냅니다. [삽입 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L20-L35)은 `BENCHMARK`에서 병합 정렬과 속도를 비교하고 측정 시간의 중앙값을 구할 때 사용합니다.

**용어 풀이**

안정 정렬은 비교 키가 같은 원소들의 입력 순서를 지킵니다. 최악은 같은 크기의 모든 입력 중 가장 많은 연산이 필요한 경우이고, 평균은 가정한 입력 분포에서의 기대 연산량입니다.

**병합 정렬.** 이미 정렬된 두 줄에서 맨 앞의 값끼리 비교해 [작은 쪽을 결과에 넣습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L27-L40). 예를 들어 [1, 4]와 [2, 3]을 합치면 1, 2, 3을 차례로 꺼낸 뒤 남은 4를 붙입니다. 처음에는 [원소 한 개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L25)를 정렬된 구간으로 보고, 한 단계마다 구간 폭을 1, 2, 4 순으로 [두 배씩 키웁니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L42-L43). 단계마다 n개를 처리하고 단계 수가 약 log₂n이므로 [평균·최악 O(n log n)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L12-L44), 추가 공간 O(n)입니다. [동률이면 왼쪽](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37) 구간에서 먼저 가져와 입력 순서를 보존합니다.

**삽입 정렬.** 이미 정렬된 앞부분에서 현재 키보다 [큰 값만 한 칸씩](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58) 밀어 넣습니다. 역순 입력은 이동 횟수가 1+2+…+(n−1)이므로 [최악 O(n²)](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L50-L58), 일반적인 무작위 입력에서도 평균 O(n²)입니다. [이미 정렬된 입력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L55)은 O(n)입니다. 동률 원소를 밀지 않아 안정적이며 [결과 복사본](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L49)은 O(n)입니다.

**같은 키인데 어떻게 순서가 바뀐 걸 알 수 있나요?** 아래에서 알파벳만 비교합니다. 숫자는 같은 A 두 개를 구별하도록 붙인 입력 순번입니다.

| 구분 | 순서 | 두 A의 순번 |
|---|---|---|
| 입력 | `(B, 1) → (A, 2) → (A, 3)` | 2 → 3 |
| 두 정렬의 실제 출력 | `(A, 2) → (A, 3) → (B, 1)` | 2 → 3 유지 |
| 불안정 정렬에서 가능한 출력 예시 | `(A, 3) → (A, 2) → (B, 1)` | 3 → 2 역전 |

두 출력 모두 알파벳은 A, A, B 순입니다. **불안정 정렬도 입력에 따라 동률 순서를 유지할 수 있습니다.** 그래서 한 번의 실행 결과만으로 안정성을 증명할 수는 없습니다. 모든 입력에서 동률을 어떻게 처리하는지 코드를 확인해야 합니다.

- **병합 정렬**은 [`<=`로 왼쪽을 먼저 선택합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L31-L37). 왼쪽 구간은 입력에서 오른쪽 구간보다 앞에 있었습니다. 여기서 `<`로 바꾸면 두 A가 만날 때 오른쪽의 3번이 먼저 나옵니다.
- **삽입 정렬**은 [`>`로 현재 값보다 큰 항목만 오른쪽으로 밉니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L54-L58). `>=`로 바꾸면 3번 A를 끼워 넣을 때 앞에 있던 2번 A까지 밀어냅니다.

[단위 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L195-L203)는 **반환값에서 동률 순서가 유지되는지**와 **원본 목록이 그대로인지**를 각각 검사합니다. 안정성은 첫 번째 조건입니다.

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

**함수 직접 호출 결과**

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

<a id="q3-5"></a>

### 3-5. 역색인은 순회 검색보다 왜 빠른가?

> **발표 답변** — [커밋을 쓸 때 단어별 ID 목록을 만들어 두므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31) 검색할 때 매번 전체 메시지를 읽지 않아도 됩니다. 검색어 길이와 건당 출력량을 고정하면 [단어 한 개의 목록 조회](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L42-L51)는 평균 O(1), [k건 출력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146)은 O(k)입니다. 흔한 단어는 출력 비용이 크고 저장 공간도 추가로 듭니다. [여러 단어라면 가장 짧은 목록에서 후보를 추린 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L53-L62) 원문으로 순서와 연속성을 확인합니다.

**코드로 확인하기**

역색인은 단어에서 그 단어가 나온 커밋을 찾는 표입니다. 순회 검색은 질의할 때마다 전체 메시지를 확인합니다. 대신 [커밋을 저장할 때 단어별·작성자별로 ID를 등록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31)하면 검색 시 관련 ID부터 읽을 수 있습니다. 그 대가로 쓰기 시간과 목록 저장 공간이 필요합니다.

<details>
<summary>코드 보기 · 검색하기 전에 만들어 두는 정보 · index.py 20–31행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31)

```python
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
```

</details>

100만 건 중 login이 10건에만 있다면 [딕셔너리에서 목록 하나를 찾아 해시 10개를 꺼냅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51). 키 길이와 건당 출력량을 일정하게 보면 조회는 평균 O(1), [결과 k건을 가져와 출력하는 비용](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146)은 O(k)입니다. 따라서 평균 O(1+k)이며, 흔한 단어가 90만 건과 일치하면 90만 건을 출력해야 합니다.

<details>
<summary>코드 보기 · 한 단어를 찾을 때 조회와 출력 비용 · index.py 42–51행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L42-L51)

```python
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
```

</details>

검색 문구가 fix login error이고 각 목록이 90만·10·50만 건이면 [10건인 login부터 시작합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L53-L57). 후보가 나머지 두 목록에도 있는지 보면 됩니다. 실제 함수는 [시작 목록까지 포함해 세 목록을 검사](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L65-L69)하므로 최대 30번 확인합니다. 중간에 하나라도 빠지면 즉시 탈락합니다.

<details>
<summary>코드 보기 · 가장 짧은 목록으로 후보를 줄이는 이유 · index.py 53–62행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L53-L62)

```python
# 2. 가장 짧은 목록에서 시작해 모든 단어가 있는 커밋만 남긴다.
smallest = min(postings, key=len)
for commit_hash in smallest:
    if not self._has_all_words(commit_hash, postings):
        continue

    # 3. "fix login"을 찾을 때 "fix slow login"은 제외한다.
    message = graph.get(commit_hash).message
    if self._contains_phrase(message.lower().split(), phrase):
        yield commit_hash
```

</details>

세 단어를 모두 포함한 fix critical login error는 순서가 맞아도 연속하지 않습니다. [길이 3인 구간을 한 칸씩 비교](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)하면 fix critical login과 critical login error 모두 불일치합니다. 반대로 fix login error today는 첫 세 단어가 일치하므로 통과합니다.

<details>
<summary>코드 보기 · 모든 단어가 있는데도 탈락하는 경우 · index.py 72–79행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79)

```python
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

**3-5 데모 실행과 실제 화면**

```powershell
python demo.py 3-5
```

```text
=== 3-5  단어 순서와 연속성 ===

mini-git> init Ada
Initialized repository.
Current branch: main
Current user: Ada

mini-git> commit "login feature added"
[main 00000001] login feature added

mini-git> commit "feature login added"
[main 00000002] feature login added

mini-git> commit "login new feature added"
[main 00000003] login new feature added

mini-git> commit "login added"
[main 00000004] login added

mini-git> search login
commit 00000001 (Ada, 2026-12-17 12:30:17.239839+00:00)
login feature added
commit 00000002 (Ada, 2026-12-17 12:30:17.239839+00:00)
feature login added
commit 00000003 (Ada, 2026-12-17 12:30:17.239839+00:00)
login new feature added
commit 00000004 (Ada, 2026-12-17 12:30:17.239839+00:00)
login added

mini-git> search "login feature"
commit 00000001 (Ada, 2026-12-17 12:30:17.239839+00:00)
login feature added

mini-git> search "feature login"
commit 00000002 (Ada, 2026-12-17 12:30:17.239839+00:00)
feature login added

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 3-5 --explain
```

```text
=== 3-5  단어가 같으면 문구도 일치하는가? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  add      후보   2, 3
  login    후보   2
  feature  후보   2, 3
  두 단어의 공통 후보 메시지   Add login feature
  login feature  결과   2
  feature login  결과   없음
  확인  후보가 같아도 순서가 다르면 탈락합니다.
```

</details>

**용어 풀이**

순회 검색은 각 메시지를 읽어 조건을 검사합니다. 역색인은 커밋을 쓸 때 [단어별로 해시를 모아](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L20-L31) 둡니다. 교집합은 여러 목록에 모두 들어 있는 해시만 고르는 연산이며 후보 수를 줄이는 데 씁니다.

**예제에 적용하기** — 순회 검색은 질의마다 전체 메시지의 문자를 읽어 일치 여부를 검사합니다. 역색인은 [토큰](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51) 또는 [작성자명](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L33-L34)에서 해시 목록으로 바로 이동합니다. 키 길이와 레코드당 출력량을 상수로 보면 단일 토큰의 평균 비용은 O(1+k)이며 [k는 결과 수](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146)입니다.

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

**함수 직접 호출 결과**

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

<a id="q4-1"></a>

### 4-1. 커밋 수가 10배 늘면 어디가 병목이고 어떻게 개선하는가?

> **발표 답변 · 병목과 개선안** — 이 예제에서 가장 먼저 줄일 비용은 **PATH가 답을 찾은 뒤에도 계속하는 탐색**입니다. [현재 BFS는 출발점을 발견해도 큐가 빌 때까지 돕니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99). 마지막 두 커밋의 거리는 항상 1인데 커밋을 100개에서 1,000개로 늘리자 이웃을 조회한 커밋 수도 100개에서 1,000개로 늘었습니다. **출발점의 최단 거리가 정해지는 즉시 탐색을 멈추고, [경로 복원 때는 거리 표에 없는 이웃을 건너뛰겠습니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L109).**
>
> **LOG는 반복 정렬과 전체 출력이 병목입니다.** [날짜순·작성자순은 조회할 때마다 전체를 다시 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)하므로 새 커밋이 없으면 이전 정렬 결과를 재사용하겠습니다. 전체 이력을 화면에 쓰는 비용은 한 번에 50건씩 보여 주는 선택 옵션으로 줄이겠습니다. **SEARCH는 흔한 단어의 결과 출력이 병목입니다.** [색인에서 단어를 찾는 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51)가 빨라도 [일치한 커밋은 모두 꺼내 출력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146)해야 하므로 결과가 많은 검색에도 같은 옵션을 적용하겠습니다.

**어디가 느려지고, 무엇을 바꾸면 어떤 비용이 줄어드나요?**

병목은 실제로 응답을 늦추거나 메모리 사용량을 제한하는 작업입니다. 아래 표는 커밋당 평균 부모 수와 메시지 길이가 비슷하다고 가정합니다. 어떤 명령이 전체 실행 시간에서 가장 큰 비중을 차지하는지는 사용 빈도와 측정값에 따라 달라집니다.

| 사용 상황 | 현재 병목 | 개선할 부분 | 효과를 판단할 지표 |
|---|---|---|---|
| 가까운 두 커밋의 [PATH](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99) | 짧은 경로에도 연결된 전체 이력을 방문하고 거리를 저장 | 출발점 최초 발견 시 BFS 종료 | 이웃을 읽은 커밋 수, 거리 표 크기, 응답 시간 |
| 같은 목적지로 PATH 반복 | 매 요청마다 [같은 거리 표를 다시 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97) | 자주 쓰는 목적지의 완성된 거리 표만 제한적으로 보관 | 반복 계산 횟수, 재사용 비율, 보관한 표의 메모리 |
| [기본 LOG](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55) | 모든 커밋의 남은 부모 수 계산과 [모든 메시지 출력](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L46-L55) | 일부만 읽을 때는 페이지 단위로 출력하고 이어서 읽을 위치 보존 | 첫 화면이 나오는 시간, 실제 출력 건수 |
| [날짜·작성자순 LOG](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L92-L95) | 변경이 없어도 전체 병합 정렬 반복 | 정렬 기준별 해시 순서를 보관하고 새 커밋을 쓰면 폐기 | 같은 조회를 두 번 했을 때 정렬 호출 횟수 |
| [흔한 단어 SEARCH](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51) | 결과 k건의 레코드를 가져와 출력 | 처음 50건을 보여 주고 다음 요청에서 이어서 조회 | 첫 화면에 읽은 레코드 수, 첫 응답 시간 |
| 긴 문구 SEARCH | [공통 후보마다 원문을 읽고](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L53-L62) [연속 구간을 다시 비교](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L72-L79) | 문구 검색이 잦을 때만 단어 등장 위치도 색인에 저장 | 원문을 다시 읽은 수, 색인 크기, 커밋 등록 시간 |

**4-1 데모 실행과 실제 화면**

```powershell
python demo.py 4-1
```

```text
=== 4-1  짧은 이력에서 경로와 검색 결과 수 비교 ===

mini-git> init A
Initialized repository.
Current branch: main
Current user: A

mini-git> commit "item rare"
[main 00000001] item rare

mini-git> commit item
[main 00000002] item

mini-git> commit item
[main 00000003] item

mini-git> path 00000002 00000003
Path: 00000002 -> 00000003

mini-git> log
commit 00000001 (A, 2026-12-17 12:30:17.331905+00:00)
item rare
commit 00000002 (A, 2026-12-17 12:30:17.331905+00:00)
item
commit 00000003 (A, 2026-12-17 12:30:17.331905+00:00)
item

mini-git> search rare
commit 00000001 (A, 2026-12-17 12:30:17.331905+00:00)
item rare

mini-git> search item
commit 00000001 (A, 2026-12-17 12:30:17.331905+00:00)
item rare
commit 00000002 (A, 2026-12-17 12:30:17.331905+00:00)
item
commit 00000003 (A, 2026-12-17 12:30:17.331905+00:00)
item

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 4-1 --explain
```

```text
=== 4-1  일자 이력이 10배가 되면? ===
  일자 이력의 마지막 두 커밋 사이를 조회합니다.
  커밋 수   PATH 이동   이웃 조회 정점   LOG 건수   희귀어   흔한 단어
      100           1              100        100        1         100
     1000           1             1000       1000        1        1000
  병목  한 칸 이동에도 PATH가 연결된 이력을 모두 훑습니다.
  개선안  출발점의 거리가 정해지면 탐색을 멈추고 미방문 이웃은 건너뜁니다.
  확인  실제 개수입니다. 응답 시간이나 메모리 측정값은 아닙니다.
```

</details>

**해설 모드의 100개·1,000개 측정 결과** — 모든 커밋에 `item`, 첫 커밋에만 `rare`를 넣었습니다. 매번 바로 앞 커밋에서 마지막 커밋까지의 길을 물었습니다.

- **PATH**는 답에 필요한 이동이 1회로 같아도 조회한 정점 수가 10배였습니다. 같은 커밋의 이웃을 두 번 읽어도 한 번으로 셌습니다.
- **LOG**는 전체 기록을 요청했으므로 결과가 100건에서 1,000건으로 늘었습니다. 모든 결과를 다 보여 줘야 한다면 이 출력 자체는 생략할 수 없습니다.
- **SEARCH**는 `rare`가 1건으로 그대로이고 `item`만 100건에서 1,000건으로 늘었습니다. 전체 커밋 수만 보고 검색 비용이 항상 10배가 된다고 답할 수 없습니다.

[측정 코드 · review/questions.py 167–198행](https://github.com/hollith7-web/mini-git/blob/07b2dc99eb26a466e442677213f244cbcc5bcccf/review/questions.py#L167-L198)은 실제 PATH가 이웃을 읽은 서로 다른 정점 수와 각 명령의 결과 건수를 셉니다. **실행 시간과 메모리 사용량, 개선 후 속도는 측정하지 않았습니다.**

**코드로 확인하기**

**1. PATH에서 줄일 작업** — [목적지를 큐에 넣고 시작한 뒤, 큐가 모두 빌 때까지 이웃을 확인합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99). 출발점이 있는지 확인하는 줄은 반복문 밖에 있습니다. 단건 조회라면 출발점의 거리를 처음 기록했을 때 탐색을 끝내겠습니다. 비용이 모두 1인 BFS는 가까운 순서로 방문하므로 이때 출발점보다 목적지에 한 걸음 더 가까운 후보들은 모두 거리 표에 들어 있습니다.

<details>
<summary>코드 보기 · 현재 BFS가 출발점을 발견해도 종료하지 않는 이유 · graph.py 90–99행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L99)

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

**같이 고칠 조건** — 예를 들어 1–2–3에서 2→3을 찾으면 3에서 2를 발견한 순간 멈출 수 있습니다. 이때 1은 거리 표에 없습니다. [현재 복원 코드는 2의 이웃 1도 distance[neighbor]로 읽기 때문에](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L109) 종료 조건만 바꾸면 KeyError가 날 수 있습니다. `distance.get(neighbor) == next_distance`로 검사해 미방문 이웃을 건너뛰고 [기존 사전순 선택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L114)은 유지하겠습니다. 경로가 없으면 출발점을 발견하지 못하므로 여전히 해당 연결 전체를 탐색합니다.

<details>
<summary>코드 보기 · 미방문 이웃 확인과 사전순 비교 · graph.py 101–114행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)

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

**2. LOG에서 줄일 작업** — [기본 LOG는 위상 정렬이고 두 정렬 옵션은 병합 정렬입니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95). 기본 LOG는 O(V+E)이며 첫 50건만 표시해도 [초기 부모 수 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L46)은 남습니다. 날짜·작성자순은 [O(V log V)의 전체 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/sorting.py#L18-L43)이 남으므로 페이지 출력만으로 반복 정렬까지 줄일 수 없습니다. 커밋 수가 1만에서 10만으로 늘면 V log₂V의 비율은 약 12.5배입니다. 연산량 추정치이며 실행 시간이 12.5배라는 뜻은 아닙니다.

<details>
<summary>코드 보기 · 기본 LOG와 정렬 옵션의 서로 다른 비용 · repository.py 88–95행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)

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

**3. SEARCH에서 줄일 작업** — [단일 단어의 ID 목록은 바로 찾지만](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/index.py#L44-L51) [일치한 ID를 한 건씩 커밋으로 바꿔 출력합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L144-L146). 따라서 처음 50건만 요청한 경우 50건을 꺼낸 시점에 멈춰야 합니다. 1,000건을 모두 읽은 뒤 화면에서만 950건을 숨기면 조회 비용은 그대로입니다. 기본 명령은 기존처럼 전체 결과를 반환하고, 제한은 사용자가 선택하는 기능으로 추가하겠습니다.

<details>
<summary>코드 보기 · 색인 결과를 실제 커밋으로 가져오는 단계 · cli.py 142–146행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L142-L146)

```python
else:
    hashes = repo.index.by_keyword(query, repo.graph)
# 색인에서 받은 해시를 출력할 때마다 실제 커밋으로 바꾼다.
matches = (repo.graph.get(commit_hash) for commit_hash in hashes)
print_commits(matches, "No matches")
```

</details>

**4. 계산 결과를 언제 버릴까요?** 같은 목적지의 질의가 많을 때는 조기 종료로 만든 부분 표를 완성된 표처럼 재사용하면 안 됩니다. 전체 거리를 계산한 표만 저장하고, [COMMIT과 MERGE가 공통으로 기록되는 시점](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)에 거리 표와 정렬 결과를 폐기하겠습니다. 병합이 새 지름길을 만들 수 있고 정렬 결과에도 새 커밋이 필요하기 때문입니다. 메모리 사용을 제한하려면 최근에 쓴 목적지 몇 개만 보관합니다.

<details>
<summary>코드 보기 · 두 종류의 캐시를 만료시킬 후보 지점 · repository.py 65–69행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)

```python
self.graph.add(commit)
self.index.add(commit)
self.branches[self.current_branch] = commit.hash
self.next_id += 1
return commit
```

</details>

**개선 후 검증 기준** — 같은 이력에서 인접한 두 점, 양 끝점, 단절된 두 점, 최단 경로가 여럿인 두 점을 각각 조회합니다. 이전과 같은 경로와 사전순 결과를 반환하면서 가까운 경로의 방문 수가 줄어야 합니다. 같은 정렬을 연속 두 번 요청하면 한 번만 정렬하고, 새 커밋을 쓴 직후에는 다시 정렬해 새 ID가 포함되는지 확인합니다. 첫 화면만 읽을 때와 모든 페이지를 다 읽을 때의 비용은 따로 측정합니다.

**추가 대조 · 이력의 양 끝을 조회한 경우**

위 데모는 두 점의 거리를 1로 고정했습니다. 아래 기존 예제는 첫 커밋에서 마지막 커밋까지 이동하므로 경로 자체가 길어집니다. 이 경우에는 도착할 때까지 거의 모든 정점을 방문해야 해 조기 종료의 효과가 작습니다.

**함수 직접 호출 결과**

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

<a id="q4-2"></a>

### 4-2. PATH를 부모 방향으로만 허용하면 결과와 구현은 어떻게 달라지는가?

> **발표 답변 · 변경 제안** — 부모 쪽으로만 이동하면 자신과 조상만 도달 가능합니다. 1→4와 2→3은 No path이고 4→1은 4→2→1입니다. [목적지에서 거꾸로 거리를 계산하는 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)는 자식만, [출발점에서 실제 경로를 만드는 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L114)는 부모만 따라가도록 바꾸겠습니다. 두 단계 모두 부모를 따라가면 목적지가 루트인 순간 거리 계산이 끝나 버립니다.

**코드로 확인하기**

현재 [부모도 자식도 따라갈 수 있어서](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79) 1에서 4로 내려가거나 형제 2에서 3으로 갈 수 있습니다. 부모 방향만 허용하면 출발점과 그 조상만 도달 가능합니다. 1→4와 2→3은 No path, 4→1은 4→2→1, 같은 4끼리는 4 하나가 됩니다.

<details>
<summary>코드 보기 · 현재 양방향 이웃을 만드는 부분 · graph.py 74–79행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L79)

```python
def _neighbors(self, commit_hash: str) -> Iterator[str]:
    """PATH에서는 연결을 양쪽으로 걸을 수 있다. 부모 다음에 자식을 하나씩 건넨다."""
    for parent in self.commits[commit_hash].parents:
        yield parent
    for child in self.children[commit_hash]:
        yield child
```

</details>

현재 [목적지에서 출발하는 BFS](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)를 유지한다면 거리 계산에서는 **자식**을 따라가겠습니다. 목적지가 루트 1일 때 부모를 따라가면 첫 단계에서 끝납니다. 반대로 [자식 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L34-L36)을 읽으면 2와 3은 거리 1, 4는 거리 2로 계산됩니다.

<details>
<summary>코드 보기 · 목적지에서 탐색할 때 바꿀 반복문 · graph.py 90–97행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)

```python
distance = {target: 0}
queue = deque([target])
while queue:
    current = queue.popleft()
    for neighbor in self._neighbors(current):
        if neighbor not in distance:
            distance[neighbor] = distance[current] + 1
            queue.append(neighbor)
```

</details>

[출발점에서 복원하는 단계](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L112)에서는 **부모** 중 거리가 1 작은 후보만 남기겠습니다. 같은 커밋의 부모 중 목적지에 도달하지 못하는 쪽도 있으므로 거리 표에 없는 부모는 건너뜁니다. 4의 두 부모가 모두 1에 닿는 예제에서는 2가 3보다 사전순으로 앞섭니다.

<details>
<summary>코드 보기 · 출발점에서 복원할 때 바꿀 반복문 · graph.py 104–112행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L104-L112)

```python
while current != target:
    next_distance = distance[current] - 1
    candidates = []
    for neighbor in self._neighbors(current):
        if distance[neighbor] == next_distance:
            candidates.append(neighbor)

    # 같은 거리라면 경로 문자열에서 먼저 달라지는 부분을 비교한다.
    current = min(candidates, key=lambda neighbor: neighbor + "->")
```

</details>

**4-2 데모 실행과 실제 화면**

```powershell
python demo.py 4-2
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 4-2  현재 PATH가 허용하는 이동 방향 ===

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
```

</details>

```text
mini-git> path 00000001 00000004
Path: 00000001 -> 00000002 -> 00000004

mini-git> path 00000004 00000001
Path: 00000004 -> 00000002 -> 00000001

mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003

mini-git> path 00000004 00000004
Path: 00000004

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 4-2 --explain
```

```text
=== 4-2  부모 방향만 허용하면? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  요청    현재 PATH       변경 후 예상 (부모 방향만)
  1→4     1 → 2 → 4       No path
  4→1     4 → 2 → 1       4 → 2 → 1
  2→3     2 → 1 → 3       No path
  4→4     4               4
  확인  현재는 양방향입니다. 오른쪽은 설계 변경 예상입니다.
```

</details>

**현재 코드에서 변경할 부분** [CommitGraph._neighbors, CommitGraph.shortest_path · graph.py L74–97](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L74-L97) [CommitGraph.shortest_path · graph.py L101–114](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L101-L114)

**용어 풀이**

도달 가능하다는 말은 허용된 방향으로 목적지까지 가는 길이 있다는 뜻입니다. 역방향 탐색은 목적지에서 시작해 실제 이동을 거꾸로 따라가며 어떤 출발점이 여기에 닿을 수 있는지 찾습니다.

**결과.** 출발점 자신과 그 조상만 도착 가능합니다. 공통 예제에서 1→4와 형제 사이 2→3은 `No path`가 됩니다. 4→1은 두 부모 중 사전순이 앞선 2를 거쳐 4→2→1이고, [4→4](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L85-L86)는 그대로 4 하나입니다.

**구현.** 현재 알고리즘은 [목적지부터 거리를 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L90-L97)합니다. 이를 유지하려면 역방향 BFS 단계에서는 **[자식 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L32-L36)**을 따라가 목적지에 도달할 수 있는 후손의 거리를 채웁니다. 출발점에서 복원할 때는 **[부모 목록](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/models.py#L21-L22)** 중 거리가 1 작은 최소 해시를 고릅니다. 두 단계의 이웃을 모두 부모로 바꾸면 목적지가 루트인 경우 첫 BFS가 즉시 끝나 후손의 거리를 잃습니다.

**더 살펴볼 점** — 검증할 때는 방향을 뒤집은 쌍을 함께 씁니다. 부모 전용 규칙에서 목적지가 1이면 역방향 BFS가 자식 2와 3, 이어서 4를 발견합니다. 반대로 목적지가 4이면 이 예제에서 4의 자식이 없어 1의 거리가 기록되지 않습니다. [기존 무방향 경로 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L160-L166)의 기준 그래프도 자식에서 부모로만 이동하도록 바꿔야 합니다. [변경 전 대조 기준 · test_mini_git.py L155–184](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L184)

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

**함수 직접 호출 결과**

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

<a id="q4-3"></a>

### 4-3. 작성자 정렬에도 부모 우선 조건을 추가하면 어떻게 해결하는가?

> **발표 답변** — **부모가 모두 나온 커밋만 후보로 넣고 그중 작성자 이름이 가장 앞서는 커밋을 꺼내겠습니다.** 지금은 [작성자순 LOG가 전체 커밋을 한 번에 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)하기 때문에 자식 Ada가 부모 Alice보다 먼저 나옵니다. 이를 고치려면 [Kahn 위상 정렬에서 부모 수가 0이 되는 조건](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L40-L55)은 유지하고, 먼저 들어온 순서대로 꺼내던 큐를 [작성자명과 등록 순번을 비교하는 최소 힙](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L9-L27)으로 바꿉니다. 예제에서는 1 다음에 Ada의 3이 먼저 나오지만 같은 Ada의 4는 부모 2가 아직 남아 있어 기다립니다. 최종 순서는 **1 → 3 → 2 → 4**입니다.

**현재 동작과 제안 코드의 범위** — 실제 `LOG --sort-by=author`는 기존대로 작성자명으로 전체 정렬합니다. 아래 변경안은 [평가용 파일](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py)에 따로 구현했고 `python demo.py 4-3 --explain`에서 기존 결과와 비교할 수 있습니다. 아래 두 단계는 요구사항이 바뀌었을 때 실제 프로그램에 적용하는 방법입니다.

**코드로 확인하기**

#### 1. 작성자순 LOG가 호출하는 함수만 바꿉니다

[cli.py의 LOG 분기](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L106-L114)는 이미 작성자 옵션을 `repo.log("author")`로 전달합니다. 명령 해석은 그대로 둡니다. [repository.py의 Repository.log](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)에서 바꿀 핵심은 마지막 반환문입니다.

```diff
-    return merge_sort(commits, key=lambda commit: commit.author)
+    return list(author_first(self.graph))
```

기존 호출은 모든 커밋의 이름을 비교합니다. 새 호출은 **부모와 자식의 연결까지 확인할 수 있도록 그래프 전체를 전달**합니다. `author_first`가 커밋을 한 건씩 내보내므로 `list(...)`로 모아 기존 작성자순 반환 형태를 유지합니다.

<details>
<summary>적용할 코드 보기 · mini_git/repository.py의 import와 log 메서드 전체</summary>

먼저 [review/author_order.py](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py)를 `mini_git/author_order.py`로 복사합니다. 그다음 `mini_git/repository.py` 상단의 기존 import 옆에 한 줄을 추가합니다.

```python
from .author_order import author_first
```

`Repository` 클래스 안의 기존 `log` 메서드를 아래 코드로 교체합니다. 기본 LOG의 큐와 날짜순의 병합 정렬은 유지합니다.

```python
    def log(self, order: str | None = None) -> Iterable[Commit]:
        if order is None:
            return self.graph.topological_order()
        if order == "date":
            commits = self.graph.commits.values()
            return merge_sort(commits, key=lambda commit: commit.timestamp)
        return list(author_first(self.graph))
```

</details>

#### 2. 새 함수에서는 후보를 넣는 조건과 꺼내는 순서를 구분합니다

**최소 힙**은 가장 작은 항목을 먼저 꺼낼 수 있도록 원소의 위치를 관리하는 자료구조입니다. 이 예제에서는 가장 작은 항목이 **현재 출력할 수 있는 커밋 중 이름이 사전순으로 가장 앞선 사람의 커밋**입니다.

| 작업 | [기존 기본 LOG](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L38-L55) | [제안한 작성자순 LOG](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L9-L27) |
|---|---|---|
| 후보가 될 조건 | 남은 부모 수가 0 | 동일합니다. 이름이 아무리 앞서도 부모가 남으면 제외합니다. |
| 후보 등록 | `ready.append(child)` | `push(ready, priority[child])`로 우선순위를 함께 넣습니다. |
| 다음 후보 선택 | `ready.popleft()`로 가장 먼저 들어온 커밋을 꺼냅니다. | `pop_smallest(ready)`로 가장 작은 우선순위의 커밋을 꺼냅니다. |
| 출력 후 처리 | 그 자식들의 남은 부모 수를 1씩 줄입니다. | 동일합니다. 0이 된 자식은 **다음 선택 전에** 바로 힙에 넣습니다. |

[비교할 값](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L15-L19)은 `(commit.author, sequence, key)`입니다. 첫째 값은 작성자명, 둘째는 커밋이 저장소에 등록된 순번, 셋째는 커밋을 다시 찾을 해시입니다. 이름이 같으면 등록 순번이 빠른 후보를 고릅니다. 이 동률 규칙은 **동시에 출력 가능한 후보끼리만** 적용합니다. 아직 부모가 남아 있는 커밋은 등록 순번도 비교하지 않습니다.

<details>
<summary>제안 코드 보기 · author_first 전체 · review/author_order.py 9–27행</summary>

[실행한 원본](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L9-L27)

```python
def author_first(graph: CommitGraph) -> Iterator[Commit]:
    """부모가 모두 나온 후보 중 작성자명, 등록 순번이 가장 작은 커밋을 꺼낸다."""
    remaining = {}
    priority = {}
    ready = []

    for sequence, (key, commit) in enumerate(graph.commits.items()):
        remaining[key] = len(commit.parents)
        priority[key] = (commit.author, sequence, key)
        if remaining[key] == 0:
            push(ready, priority[key])

    while ready:
        author, sequence, key = pop_smallest(ready)
        yield graph.commits[key]
        for child in graph.children[key]:
            remaining[child] -= 1
            if remaining[child] == 0:
                push(ready, priority[child])
```

`remaining`은 커밋별로 남은 부모 수, `priority`는 비교할 값, `ready`는 지금 출력 가능한 후보만 들어 있는 힙입니다. 시작할 때 루트를 넣는 곳과 반복 중 마지막 부모를 처리하는 곳 모두 `push`로 바꿔야 합니다.

</details>

<details>
<summary>최소 힙 코드 보기 · push와 pop_smallest · review/author_order.py 30–60행</summary>

[삽입](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L30-L39)은 새 원소를 끝에 추가한 뒤 위쪽 원소보다 작으면 자리를 바꿉니다. [삭제](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L42-L60)는 맨 위의 최솟값을 꺼낸 뒤 마지막 원소를 위에 놓고 더 작은 자식과 교환하며 내립니다. 여기서 위아래 관계는 힙 내부의 위치를 가리킵니다. 커밋의 부모 관계는 변경하지 않습니다.

```python
def push(heap, item):
    """맨 뒤에 넣은 후보를 부모보다 작은 동안 위로 올린다."""
    heap.append(item)
    index = len(heap) - 1
    while index > 0:
        parent = (index - 1) // 2
        if heap[parent] <= heap[index]:
            break
        heap[parent], heap[index] = heap[index], heap[parent]
        index = parent


def pop_smallest(heap):
    """가장 작은 후보를 꺼내고 마지막 후보를 더 작은 자식과 바꾸며 내려보낸다."""
    smallest = heap[0]
    last = heap.pop()
    if not heap:
        return smallest

    heap[0] = last
    index = 0
    while 2 * index + 1 < len(heap):
        child = 2 * index + 1
        right = child + 1
        if right < len(heap) and heap[right] < heap[child]:
            child = right
        if heap[index] <= heap[child]:
            break
        heap[index], heap[child] = heap[child], heap[index]
        index = child
    return smallest
```

</details>

#### 3. 왜 3 다음에 같은 Ada의 4를 바로 꺼내지 않나요?

| 출력 직전 후보 | 선택 | 선택한 이유와 다음 상태 |
|---|---|---|
| 1 Alice | 1 | 유일한 루트입니다. 1을 출력하면 2와 3이 준비됩니다. |
| 2 Bora, 3 Ada | 3 | 둘 다 부모 조건을 만족하며 Ada가 Bora보다 앞섭니다. 4의 남은 부모 수는 2에서 1로 줄어듭니다. |
| 2 Bora | 2 | 4는 부모 2가 남아 후보가 아닙니다. 2를 출력하면 4의 남은 부모 수가 0이 됩니다. |
| 4 Ada | 4 | 이제 부모 2와 3이 모두 나왔습니다. |

**기본 LOG를 한 뒤 작성자순으로 안정 정렬하면 안 되나요?** [안정 정렬](#q3-4)은 같은 작성자 안에서만 기존 순서를 지킵니다. 기본 LOG의 `1 → 2 → 3 → 4`를 [작성자명으로 다시 정렬](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L88-L95)하면 `3 → 4 → 1 → 2`가 됩니다. 같은 Ada Lee의 3과 4는 순서를 지켰지만, 3은 부모 1(Alice Kim)보다 앞섰습니다. **작성자가 달라도 부모가 먼저 나와야 한다면** 전체를 다시 정렬할 수 없습니다.

[제안 코드의 `author_first`](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/author_order.py#L9-L27)는 부모가 모두 출력된 후보끼리만 이름을 비교합니다. 후보 중 이름이 같으면 우선순위 튜플의 두 번째 값인 등록 순번 `sequence`가 작은 쪽이 먼저입니다. 이 예제에서 4가 3 다음에 바로 나오지 못하는 이유는 부모 2가 아직 남아 있어 4가 후보에 들어가지 못했기 때문입니다.

**시간과 공간** — 커밋 V개가 힙에 한 번씩 들어갔다 나오고 연결 E개를 한 번씩 확인합니다. 이름 비교 비용을 상수로 보면 시간은 O(E + V log V), 남은 부모 수와 우선순위 표, 힙의 추가 공간은 O(V)입니다.

**4-3 데모 실행과 실제 화면**

```powershell
python demo.py 4-3
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 4-3  현재 기본 로그와 작성자순 로그 비교 ===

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
```

</details>

```text
mini-git> log
commit 00000001 (Alice Kim, 2026-12-17 12:30:17.521721+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:17.521721+00:00)
Add login feature
commit 00000003 (Ada Lee, 2026-12-17 12:30:17.521721+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:17.521721+00:00)
Merge branch 'feature'

mini-git> log --sort-by=author
commit 00000003 (Ada Lee, 2026-12-17 12:30:17.521721+00:00)
Add payment feature
commit 00000004 (Ada Lee, 2026-12-17 12:30:17.521721+00:00)
Merge branch 'feature'
commit 00000001 (Alice Kim, 2026-12-17 12:30:17.521721+00:00)
Initial commit
commit 00000002 (Bora Park, 2026-12-17 12:30:17.521721+00:00)
Add login feature

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 4-3 --explain
```

```text
=== 4-3  작성자순에도 부모 우선 조건을 넣으면? ===
  부모 → 자식   1 → 2, 3   |   3과 2를 병합해 4 생성
  현재 기본 1(Alice Kim) → 2(Bora Park) → 3(Ada Lee) → 4(Ada Lee)
  현재 작성자순 3(Ada Lee) → 4(Ada Lee) → 1(Alice Kim) → 2(Bora Park)
  제안 코드 실행 1(Alice Kim) → 3(Ada Lee) → 2(Bora Park) → 4(Ada Lee)
  확인  4도 Ada지만 부모 2가 나오기 전에는 선택할 수 없습니다.
```

</details>

해설 모드에서 비교한 앞의 두 줄은 제출 프로그램의 기본 LOG와 작성자순 LOG입니다. **제안 코드 실행** 줄은 같은 그래프를 평가용 `author_first`에 넘겨 실제로 얻은 결과입니다.

**실제 적용 시 바뀌어야 하는 테스트** — [기존 작성자순 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L139-L150)의 그래프는 위 데모와 다릅니다. 여기서는 01(C)과 03(A)이 루트이고 02(A)는 01의 자식입니다. 따라서 새 조건에서 기대 순서는 `03, 01, 02, 04`입니다. 현재 제출물은 기존 요구를 유지하므로 그 테스트의 기대값도 유지했습니다. 적용 후에는 모든 부모가 자식보다 먼저 나왔는지, 동시에 준비된 동일 작성자끼리 등록 순번을 따르는지, 기본 LOG와 날짜순은 그대로인지 따로 확인합니다.

**함수 직접 호출 결과**

```text
None [('00000001', 'Alice Kim'), ('00000002', 'Bora Park'), ('00000003', 'Ada Lee'), ('00000004', 'Ada Lee')]
author [('00000003', 'Ada Lee'), ('00000004', 'Ada Lee'), ('00000001', 'Alice Kim'), ('00000002', 'Bora Park')]
```

**제안 코드와 비교** — 기본 로그 1·2·3·4, 현재 작성자순 3·4·1·2와 달리 준비된 후보만 작성자순으로 고르면 1·3·2·4가 됩니다.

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

<a id="q4-4"></a>

### 4-4. 카운터와 난수 ID를 교체하면 테스트·재현성·디버깅은 어떻게 변하는가?

> **발표 답변** — 카운터는 저장할 때마다 1씩 증가하는 번호이고, 난수 ID는 생성기가 뽑은 값입니다. 지금은 [새 저장소마다 1부터 시작](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24)하므로 같은 순서로 커밋하면 첫 ID가 항상 `00000001`입니다. 난수로 바꾸면 같은 명령을 반복해도 ID가 달라질 수 있어 [번호를 미리 적어 둔 PATH 테스트](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L68)가 실패할 수 있습니다. 그래서 **기능 테스트는 반환된 ID로 부모 관계를 검사하고, 특정 오류를 재현할 때는 발급 순서를 고정하겠습니다.** 특히 [최단 경로가 여러 개면 ID 사전순으로 선택](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L100-L114)하므로 디버깅할 때는 명령뿐 아니라 실제 ID와 부모 목록도 기록하겠습니다. [현재 중복 ID는 예외로 거부](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L26)하므로 난수 방식에는 저장 전에 중복 후보를 다시 뽑는 절차도 추가하겠습니다.

**이 과제에서는 어느 쪽이 적합한가요?** 한 세션에서 명령을 순서대로 시연하고 결과를 대조하므로 카운터를 유지하겠습니다. [현재 ID](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69)는 커밋 내용으로 계산한 값이 아니라 번호를 최소 8자리 16진수로 표시한 값입니다. 서로 다른 저장소의 첫 커밋은 내용이 달라도 같은 ID를 받습니다. 여러 저장소에서 독립적으로 ID를 만들 때는 충분히 넓은 범위의 난수가 번호 중복 가능성을 낮출 수 있지만 유일성을 보장하지는 않습니다.

**코드로 확인하기**

현재는 [증가하는 번호를 16진수로 표시](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63)하므로 같은 작업 순서를 반복하면 같은 ID가 나옵니다. 난수 ID로 바꾸면 하드코딩한 00000001이 유효하지 않을 수 있고, [해시로 동률을 푸는 PATH](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L111-L114)에서 같은 모양의 그래프도 선택되는 길이 달라질 수 있습니다.

<details>
<summary>코드 보기 · 현재 커밋 ID 발급 위치 · repository.py 54–63행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L63)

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
```

</details>

현재 [중복 검사는 기존 기록을 지키고 예외를 냅니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L25-L26). 난수 방식에서는 등록 전에 중복 후보를 버리고 다시 뽑겠습니다. 후보가 A, A, B라면 첫 커밋은 A, 둘째는 중복 A를 건너뛴 B가 되어야 합니다. 재시도 상한을 넘기면 등록 전 상태를 유지하고 실패를 알리겠습니다.

<details>
<summary>코드 보기 · 중복을 거부하는 현재 코드와 재시도 제안 · graph.py 23–32행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L32)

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
```

</details>

테스트에는 고정 시드나 정해진 후보열을 넣고 [저장 결과로 반환된 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)에서 실제 ID를 읽어 부모와 경로를 검사하겠습니다. 디버깅에는 ID와 부모 쌍을 남기고, 카운터로 복귀할 때도 기존 ID를 건너뛰겠습니다. 고정 시드는 시험을 반복하기 위한 설정이며 충돌 가능성 자체를 없애지는 않습니다.

<details>
<summary>코드 보기 · 테스트에서 재현할 상태 변화 · repository.py 65–69행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)

```python
self.graph.add(commit)
self.index.add(commit)
self.branches[self.current_branch] = commit.hash
self.next_id += 1
return commit
```

</details>

**4-4 데모 실행과 실제 화면**

```powershell
python demo.py 4-4
```

```text
=== 4-4  새 세션에서 ID 발급 순서 비교 ===

[세션 A]

mini-git> init A
Initialized repository.
Current branch: main
Current user: A

mini-git> commit same
[main 00000001] same

mini-git> commit same
[main 00000002] same

mini-git> quit

[세션 B]

mini-git> init B
Initialized repository.
Current branch: main
Current user: B

mini-git> commit same
[main 00000001] same

mini-git> commit same
[main 00000002] same

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 4-4 --explain
```

```text
=== 4-4  카운터를 난수 ID로 바꾸면? ===
  세션 A  00000001 → 00000002  둘째의 부모=00000001
  세션 B  00000001 → 00000002  둘째의 부모=00000001
  변경 후 예상  난수 후보 A, A, B → 둘째 A를 거부하고 B로 재시도
  확인  현재 두 세션은 같은 번호를 발급합니다. 난수 재시도는 제안입니다.
```

</details>

**현재 코드에서 변경할 부분** [Repository.__init__ · repository.py L17–24](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L17-L24) [Repository._record · repository.py L54–69](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L69) [CommitGraph.add · graph.py L23–31](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L31)

#### 1. 테스트에서 어떤 값이 깨지고 무엇을 검사해야 하나요?

| 검사 목적 | 현재 코드에서 확인할 부분 | 난수로 바꿀 때의 검사 방법 |
|---|---|---|
| CLI 명령과 출력 | [입력과 기대 출력에 모두 번호가 들어갑니다.](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L45-L68) | 첫 ID가 `000000af`라면 `path 00000001 00000004`의 출발점부터 없을 수 있습니다. 이 테스트에는 미리 정한 ID를 차례로 반환하는 생성기를 연결해 입력과 기대 출력을 일치시킵니다. |
| 부모와 브랜치 | [이미 반환된 커밋의 해시로 검사합니다.](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L93-L112) | 두 ID가 서로 다르고, 둘째의 유일한 부모가 첫째이며, 현재 브랜치가 둘째를 가리키면 통과입니다. 특정 번호를 요구할 필요가 없습니다. |
| 검색 | [검색 결과를 고정 번호 목록과 비교합니다.](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L113-L123) | 검색에 걸려야 할 커밋의 실제 `.hash`를 저장해 결과와 순서까지 비교합니다. |

예를 들어 [`Repository._record`가 반환하는 커밋](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)을 이용하면 두 발급 방식에 공통으로 쓸 수 있는 검사는 다음과 같습니다. 초기화한 빈 저장소에서 실행하는 예시입니다.

```python
first = repo.commit("root")
second = repo.commit("child")
assert first.hash != second.hash
assert second.parents == (first.hash,)
assert repo.head == second.hash
```

#### 2. 재현하려는 것이 ID인가요, 경로인가요, 출력 전체인가요?

**재현성**은 같은 조건에서 같은 현상을 다시 관찰할 수 있는 성질입니다. 카운터도 앞에 커밋이 하나 더 들어가면 이후 번호가 밀립니다. 또 [시각은 저장할 때마다 현재 UTC 시각을 읽으므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L57-L63) ID가 같아도 전체 출력까지 같지는 않습니다.

**시드**는 의사난수 생성기의 시작 상태를 정하는 값입니다. 같은 생성 방식과 시드, 같은 순서와 횟수로 값을 뽑으면 같은 후보열을 얻습니다. 중간에 한 번 더 뽑으면 이후 값이 밀릴 수 있습니다. [기존 테스트의 `Random(135)`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/tests/test_mini_git.py#L155-L164)는 시험용 그래프의 부모 선택을 반복하기 위한 설정입니다. 현재 커밋 ID 발급에는 쓰지 않습니다.

**같은 그래프인데 PATH가 달라지는 예** — 루트 R에서 왼쪽 L과 오른쪽 U로 갈라졌다가 M에서 병합합니다. R에서 M까지 두 길은 모두 간선 2개입니다. [BFS로 거리를 구한 뒤](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L87-L98) [거리를 1 줄이는 후보 중 사전순으로 앞선 ID를 고릅니다.](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L100-L114)

| 실험 | L의 ID | U의 ID | 선택된 경로 |
|---|---|---|---|
| 처음 발급 | `00000002` | `00000003` | R → L → M |
| 두 ID만 교환 | `00000003` | `00000002` | R → U → M |

<details>
<summary>PowerShell에서 두 경우 비교하기 · 현재 그래프에 ID를 직접 지정하는 실험</summary>

```powershell
@'
from datetime import datetime, timezone
from mini_git.graph import CommitGraph
from mini_git.models import Commit

for left, right in [("00000002", "00000003"), ("00000003", "00000002")]:
    graph = CommitGraph()
    root, end = "00000001", "00000004"
    for key, name, parents in [(root, "R", ()), (left, "L", (root,)),
                               (right, "U", (root,)), (end, "M", (left, right))]:
        graph.add(Commit(key, name, "Ada", datetime.now(timezone.utc), parents))
    path = graph.shortest_path(root, end)
    print(" -> ".join(graph.get(key).message for key in path), len(path) - 1)
'@ | python -
```

```text
R -> L -> M 2
R -> U -> M 2
```

</details>

**디버깅할 때**는 명령 순서, 현재 브랜치, 각 커밋의 실제 ID와 부모 ID 목록, PATH의 출발점과 목적지를 함께 남깁니다. 위 사례는 두 번 모두 가운데 ID가 `00000002`입니다. ID와 커밋의 대응을 기록하지 않으면 서로 다른 분기를 거쳤다는 사실을 놓칩니다. 먼저 최단 거리가 2인지 확인하고, 그다음 두 후보 중 사전순으로 앞선 ID를 골랐는지 확인합니다.

#### 3. 중복이 발생하거나 카운터로 되돌리면 어떻게 하나요?

여기서 **충돌**은 서로 다른 커밋에 같은 ID 문자열을 발급하려는 상황입니다. [현재 `CommitGraph.add`](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/graph.py#L23-L32)는 같은 ID가 이미 있으면 덮어쓰기 전에 `ValueError`를 냅니다. [4-4 데모의 A, A, B 문구](https://github.com/hollith7-web/mini-git/blob/3361e53e6b3b78bbda68833d6f40c070c08633dd/review/questions.py#L218-L225)는 변경 후 기대 동작을 설명합니다. 실제 재시도는 아래와 같이 제안합니다.

1. **발급 전 검사** — [`_record`에서 커밋을 만들기 전](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L54-L63)에 후보를 뽑고 `candidate in self.graph.commits`이면 다시 뽑습니다. 테스트에서는 후보를 A, A, B로 고정합니다. 첫 커밋은 A, 둘째는 A를 건너뛰고 B가 되어야 합니다. 이렇게 하면 우연히 중복이 나올 때까지 기다릴 필요가 없습니다.
2. **계속 중복될 때** — 예를 들어 커밋당 최초 시도를 포함해 10회로 제한하면 고장 난 생성기가 같은 값만 반환해도 무한 반복을 막습니다. 10은 제안값입니다. 전부 중복이면 [그래프·역색인·브랜치를 갱신하기 전](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)에 실패를 알리고, 세 곳 모두 호출 전 상태인지 검사합니다.
3. **카운터로 복귀할 때** — 빈 저장소라면 1부터 시작합니다. 기존 이력을 유지한다면 과거 ID와 부모 참조는 그대로 두고 이미 사용한 번호를 건너뜁니다. 예를 들어 `00000001`과 `00000003`이 있으면 2를 발급하고 다음에는 3을 건너뛰어 4를 발급합니다.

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

**함수 직접 호출 결과**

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

<a id="q5-1"></a>

#### Diff

> **발표 답변** — DIFF는 [두 파일에서 순서를 지키면서 가장 많이 남길 수 있는 공통 줄을 계산](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L14-L26)하고 나머지 줄만 삭제하거나 추가합니다. [두 선택의 공통 길이가 같으면 삭제부터 표시합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L31-L41). keep와 old가 keep와 new로 바뀌면 keep를 유지하고 `- old`, `+ new` 순으로 출력합니다.

**코드로 확인하기**

DIFF는 두 파일에서 줄의 순서를 유지하면서 공통으로 남길 수 있는 가장 긴 줄 목록을 찾습니다. 이것이 최장 공통 부분 수열입니다. [두 줄이 같으면 대각선 다음 칸에 1을 더하고, 다르면 한쪽 줄을 건너뛴 두 값 중 큰 쪽을 저장합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L14-L26). m줄과 n줄이면 표의 크기는 (m+1)×(n+1)입니다.

<details>
<summary>코드 보기 · 공통으로 남길 줄 수를 계산하는 표 · diff.py 14–26행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L14-L26)

```python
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
```

</details>

[표를 앞에서부터 읽을 때 공통 줄은 양쪽을 함께 넘깁니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L31-L41). 다르면 공통 줄을 더 많이 남기는 방향을 고릅니다. keep 다음의 old와 new처럼 어느 쪽을 건너뛰어도 공통 길이가 같으면 >= 조건 때문에 먼저 old를 삭제하고 [남은 new를 추가합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L42-L46).

<details>
<summary>코드 보기 · 같은 길이면 삭제가 먼저 나오는 이유 · diff.py 31–41행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/diff.py#L31-L41)

```python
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
```

</details>

**5-1 데모 실행과 실제 화면**

```powershell
python demo.py 5-1
```

```text
=== 5-1 diff  보너스 · 두 파일의 줄 비교 ===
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

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 5-1 --explain
```

```text
=== 5-1 diff  보너스 · 두 파일의 줄 비교 ===
[before file.txt]
keep
old

[after file.txt]
keep
new

  질문  어느 줄이 유지·삭제·추가되는가?
mini-git> diff "before file.txt" "after file.txt"
  keep
- old
+ new
  확인  공백은 유지, -는 이전 파일에서 삭제, +는 새 파일에 추가입니다.
```

</details>

```powershell
python .\demo.py diff --raw
```

**CLI 원본 실행 결과**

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

<a id="q5-2"></a>

#### Merge

> **발표 답변** — [MERGE는 현재 끝과 상대 끝을 차례대로 부모로 삼아 새 커밋을 만듭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86). main이 3, feature가 2이면 4의 부모는 3과 2이며 [main만 4로 이동](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)합니다. 어느 한쪽이 비었거나 두 끝이 같으면 거부합니다. 파일 내용이나 충돌 해결은 이 과제에서 다루지 않습니다.

**코드로 확인하기**

[분기는 기존 해시에 새 이름만 붙이지만](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L44-L48), [병합은 두 브랜치의 마지막 커밋을 부모로 삼아 새 기록을 만듭니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86). 한쪽이 비어 있거나 두 해시가 같으면 거부합니다. 현재 main이 3이고 대상 feature가 2이면 부모 순서는 3, 2입니다.

<details>
<summary>코드 보기 · 두 부모의 순서와 병합을 거부하는 조건 · repository.py 78–86행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L78-L86)

```python
def merge(self, name: str) -> Commit:
    """서로 다른 두 끝을 현재 브랜치, 상대 브랜치 순서로 부모에 기록한다."""
    target = self._branch_tip(name)
    head = self.head
    if head is None or target is None:
        raise CommandError("Cannot merge without two commits")
    if head == target:
        raise CommandError("Cannot merge identical tips")
    return self._record(f"Merge branch '{name}'", (head, target))
```

</details>

[현재 선택한 브랜치 하나만 새 해시로 옮기므로](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69) main은 4가 되고 feature는 2에 남습니다. 이후 feature에서 커밋 5를 만들면 [직전 끝인 2가 부모](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L71-L76)가 됩니다. 이 과제의 병합은 이력 관계를 기록하며 실제 파일 내용을 합치거나 충돌을 해결하지 않습니다.

<details>
<summary>코드 보기 · 병합 대상 브랜치가 제자리에 남는 이유 · repository.py 65–69행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/repository.py#L65-L69)

```python
self.graph.add(commit)
self.index.add(commit)
self.branches[self.current_branch] = commit.hash
self.next_id += 1
return commit
```

</details>

**5-2 데모 실행과 실제 화면**

```powershell
python demo.py 5-2
```

<details>
<summary>준비 명령과 실제 응답 펼치기</summary>

```text
=== 5-2 merge  보너스 · 두 부모와 브랜치 포인터 ===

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
```

</details>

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

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 5-2 --explain
```

```text
=== 5-2 merge  보너스 · 두 부모와 브랜치 포인터 ===
  질문  어느 브랜치의 끝이 이동하는가?
  저장소 상태 재현  (숫자는 커밋 번호)
  commit "Add payment feature" main=3  feature=2  |  HEAD=main(3)  |  사용자=Ada Lee
  merge feature                main=4  feature=2  |  HEAD=main(4)  |  사용자=Ada Lee
  병합 부모 (현재, 대상) = 3, 2
  switch feature               main=4  feature=2  |  HEAD=feature(2)  |  사용자=Ada Lee
  commit "Continue feature"    main=4  feature=5  |  HEAD=feature(5)  |  사용자=Ada Lee
  실제 CLI 응답
  merge feature  →  [main 00000004] Merge branch 'feature'
  ancestors 00000004  →  Ancestors: 00000003, 00000001, 00000002
  ancestors 00000005  →  Ancestors: 00000002, 00000001
  확인  feature는 2에 남아 다음 커밋 5의 부모가 됩니다.
```

</details>

```powershell
python .\demo.py merge --raw
```

**전체 CLI 기록에서 발췌**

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

<a id="q5-3"></a>

#### Benchmark

> **발표 답변** — [같은 입력을 두 정렬에 주어 각각 다섯 번 측정하고 결과가 다르면 중단합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L11-L29). 한 번의 긴 지연에 덜 흔들리도록 [측정값을 정렬해 세 번째 값인 중앙값을 밀리초로 표시합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L31-L35). 기본 입력 크기는 [250, 1,000, 2,500개](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L158-L170)이며 실행마다 시간이 달라지므로 크기에 따른 증가 폭을 비교합니다.

**코드로 확인하기**

[크기를 생략하면 250, 1,000, 2,500개를 사용합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/cli.py#L158-L170). [난수 시작값을 42로 고정하고 크기마다 목록을 한 번 만든 뒤 같은 입력으로 각각 다섯 번 측정합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L11-L20). 입력 생성 시간은 제외되며 각 정렬 내부의 복사 시간은 포함됩니다.

<details>
<summary>코드 보기 · 반복 횟수와 입력을 고정하는 위치 · benchmark.py 11–20행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L11-L20)

```python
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
```

</details>

[정렬 전후 시간 차이를 기록하고 두 결과가 다르면 중단합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L20-L29). 잘못 정렬해서 짧게 끝난 시간을 성능 향상으로 해석하지 않기 위해서입니다. 두 결과가 같다는 사실만으로 모든 입력에서 정답이라는 보장은 없으므로 별도 정렬 테스트도 필요합니다.

<details>
<summary>코드 보기 · 결과가 다르면 시간을 보고하지 않는 이유 · benchmark.py 20–29행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L20-L29)

```python
for _ in range(repeats):
    start = perf_counter()
    merged = merge_sort(items, key=int)
    merge_times.append(perf_counter() - start)

    start = perf_counter()
    inserted = insertion_sort(items, key=int)
    insertion_times.append(perf_counter() - start)
    if merged != inserted:
        raise RuntimeError("Sorting results differ")
```

</details>

[다섯 값을 정렬한 뒤 인덱스 2의 값을 골라 1,000을 곱합니다](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L31-L35). 예를 들어 1·2·2·3·50ms라면 중앙값은 2ms이고 평균은 11.6ms입니다. 한 번의 긴 지연이 덜 반영되므로 입력 크기를 늘리며 중앙값이 어떻게 변하는지 비교합니다.

<details>
<summary>코드 보기 · 세 번째 값을 선택하고 밀리초로 바꾸는 계산 · benchmark.py 31–35행</summary>

[원본에서 확인](https://github.com/hollith7-web/mini-git/blob/36c2ef5d28064d186d32e20258a767ccad0f2c4b/mini_git/benchmark.py#L31-L35)

```python
# 기본 5회라면 시간을 오름차순으로 정렬한 뒤 세 번째 값(인덱스 2)을 고른다.
middle = repeats // 2
merge_median = insertion_sort(merge_times, key=float)[middle]
insertion_median = insertion_sort(insertion_times, key=float)[middle]
print(f"{size:>9} {merge_median * 1000:>14.3f} {insertion_median * 1000:>16.3f}")
```

</details>

**5-3 데모 실행과 실제 화면**

```powershell
python demo.py 5-3
```

```text
=== 5-3 benchmark  보너스 · 정렬 시간 비교 ===

mini-git> benchmark 250 1000 2500
Median of 5 runs per sort (ms)
     Size     Merge sort   Insertion sort
      250          0.313            1.203
     1000          1.510           20.066
     2500          3.877          120.966

mini-git> quit
```

<details>
<summary>별도 해설과 내부 동작 확인 · --explain</summary>

```powershell
python demo.py 5-3 --explain
```

```text
=== 5-3 benchmark  보너스 · 정렬 시간 비교 ===
  질문  입력이 늘 때 두 정렬의 실행 시간은 얼마나 달라지는가?
mini-git> benchmark 250 1000 2500
Median of 5 runs per sort (ms)
     Size     Merge sort   Insertion sort
      250          0.257            0.912
     1000          1.319           20.749
     2500          4.567          134.097
  이번 측정  입력 250 → 2500개  |  병합 17.8배  삽입 147.0배
  확인  같은 입력에서 각 5회 측정한 중앙값입니다. 실행마다 달라집니다.
```

</details>

해설 모드의 배수는 해당 화면의 2,500개 측정값을 250개 측정값으로 나눈 수입니다. 아래 원본 기록은 다른 실행이므로 시간이 다릅니다.

```powershell
python .\demo.py benchmark --raw
```

**CLI 원본 실행 결과**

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

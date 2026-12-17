# Mini Git

커밋 그래프를 직접 만들고 탐색하는 Python CLI입니다. 커밋마다 메시지, 작성자, UTC 생성 시각, 부모를 기록합니다. 브랜치를 두 갈래로 나누고 합친 뒤, 같은 그래프에서 부모 우선 로그, 최단 경로, 전체 조상, 역색인 검색이 어떻게 동작하는지 확인할 수 있습니다. 저장소 상태는 실행 중인 프로세스의 메모리에 유지합니다.

[실행 방법](#실행) · [코드 읽는 순서](#first-read) · [요구사항별 평가 기준](#요구사항별-평가-기준) · [전체 재현 예제](#재현-예제) · [구현과 복잡도](#구현과-복잡도) · [보너스 검증](#보너스-검증) · [테스트 및 개발 이력](#테스트-및-개발-이력)

## 실행

Python **3.10 이상**이 필요합니다. Python 표준 라이브러리만 사용합니다.

```sh
git clone https://github.com/hollith7-web/mini-git.git
cd mini-git
python main.py
```

`main.py` 옆에 [mini_git](mini_git) 폴더가 있어야 합니다. 저장소 전체를 받았다면 `main.py`가 있는 폴더에서 `python main.py`를 실행합니다. `mini-git>` 뒤에 한 줄씩 명령을 입력합니다. `QUIT`, `EXIT`, EOF, Ctrl+C로 종료할 수 있습니다. 다시 실행하면 빈 세션에서 시작합니다.

### PowerShell 동료평가 시연

`main.py`가 있는 폴더에서 **PowerShell 프롬프트**에 아래 명령을 입력합니다. 이미 `mini-git>`가 보이면 먼저 `quit`으로 나옵니다. [시연 도구](demo.py)는 23문항 모두 실제 `main.py`에 명령을 보내고 `mini-git>` 입력 바로 아래에 응답을 그대로 표시합니다. [모든 문항의 실제 출력 예시](docs/evaluation-answers.md#questions)도 답변서에 있습니다. `main.py` 옆에 `mini_git`과 `review` 폴더를 함께 두세요.

```powershell
python demo.py review --step
```

Enter로 다음 문항에 넘어가고 q로 종료합니다. `review`는 23개 문항 전부, `python demo.py`는 기능과 보너스 9개만 실행합니다. `--step`을 빼면 연속 실행합니다.

| PowerShell 명령 | 화면에서 확인할 내용 |
| --- | --- |
| `python demo.py 2-1 --explain` | SWITCH, COMMIT, INIT 뒤의 HEAD와 브랜치별 끝, 지금 사용자와 과거 작성자 |
| `python demo.py 3-2 --explain` | 실제 LOG 순서로 재구성한 대기열과 남은 부모 수 |
| `python demo.py 3-3 --explain` | 최단 거리, 동률 후보, 실제 선택 경로 |
| `python demo.py 4-2 --explain` | 양방향 PATH 결과와 부모 방향으로 제한했을 때의 예상 결과 |
| `python demo.py 4-3 --explain` | 기본 LOG, 기존 작성자순, 부모 조건을 먼저 지키는 작성자순 제안 코드 비교 |
| `python demo.py 2-3` | 저장 전후의 검색, 단어 순서와 연속성 확인 |
| `python demo.py 1-2 --raw` | 해당 문항의 전체 CLI 입력과 응답 |
| `python demo.py --raw` | 기존 9개 CLI 시연의 전체 기록 |

기본 화면은 명령 사이에 빈 줄을 둡니다. `--raw`는 빈 줄 없이 출력합니다. `--explain`은 별도 해설 모드입니다. 4-3은 [평가용 최소 힙 코드](review/author_order.py)를 실행하고 4-2와 4-4는 변경 후 예상 결과를 표시합니다. 보너스는 5-1, 5-2, 5-3 번호로도 실행할 수 있습니다.

| PowerShell 명령 | 화면에서 확인할 내용 |
| --- | --- |
| `python .\demo.py 1-1` | 초기화 전 오류, main과 사용자, 빈 로그, 첫 커밋 |
| `python .\demo.py 1-2` | feature와 main의 두 커밋이 공유하는 부모 1 |
| `python .\demo.py 1-3` | 연속 병합 후 5가 4보다 먼저 나오는 로그 |
| `python .\demo.py 1-4` | 최단 경로 동률, 역방향, 단절, 동일 해시, 없는 해시 |
| `python .\demo.py 1-5` | 병합 조상 3, 1, 2와 루트의 빈 결과 |
| `python .\demo.py 1-6` | 키워드와 작성자 검색, 날짜와 작성자 정렬 |
| `python .\demo.py diff` | 임시 파일 두 개의 원문과 공통·삭제·추가 줄 |
| `python .\demo.py merge` | 병합 후 feature에서 이어 쓴 커밋의 조상 |
| `python .\demo.py benchmark` | 입력 세 크기에서 두 정렬을 각각 5회 실행한 중앙값 |

### 명령과 입력 문법

| 명령 | 결과 |
| --- | --- |
| `INIT <user_name>` | 첫 호출에서 `main`과 HEAD를 설정합니다. 두 번째부터는 이후 커밋의 작성자를 바꿉니다. |
| `BRANCH <branch_name>` | 현재 브랜치와 같은 끝 커밋을 가리키는 브랜치를 만듭니다. |
| `SWITCH <branch_name>` | HEAD가 선택하는 브랜치를 전환합니다. |
| `COMMIT <message>` | 현재 브랜치의 끝을 부모로 새 커밋을 만들고, 생성된 해시를 출력합니다. 현재 끝이 비어 있으면 부모가 없는 루트가 생깁니다. |
| `LOG` | 저장소 전체 커밋의 해시, 작성자, UTC 시각, 메시지를 부모 우선 순서로 출력합니다. |
| `LOG --sort-by=date` | 전체 로그를 UTC 타임스탬프 오름차순으로 출력합니다. |
| `LOG --sort-by=author` | 전체 로그를 작성자명 오름차순으로 출력합니다. |
| `PATH <commit1> <commit2>` | 부모 연결을 양방향으로 탐색합니다. 최소 간선 수가 같으면 해시 경로 문자열의 사전순 최솟값을 출력합니다. |
| `ANCESTORS <commit_hash>` | 부모 방향으로 도달할 수 있는 모든 조상을 한 번씩 출력합니다. |
| `SEARCH <keyword>` | 커밋 메시지의 토큰으로 검색합니다. 여러 단어는 주어진 순서대로 연속해서 일치해야 합니다. |
| `SEARCH --author=<name>` | 작성자명이 정확히 일치하는 커밋을 출력합니다. |
| `MERGE <branch_name>` | 현재 끝과 대상 끝을 두 부모로 둔 병합 커밋을 만들고 현재 브랜치를 옮깁니다. |
| `DIFF <file1> <file2>` | 두 UTF-8 텍스트 파일에서 공통, 삭제, 추가 줄을 구분해 출력합니다. |
| `BENCHMARK [n ...]` | 양의 정수 크기별로 직접 구현한 병합 정렬과 삽입 정렬을 비교합니다. 기본값은 250, 1,000, 2,500입니다. |
| `EXIT` / `QUIT` | 현재 세션을 종료합니다. |

- 명령어 자체의 대소문자는 자유입니다. 옵션 이름과 값, 브랜치명, 해시, 작성자 검색은 대소문자를 구분합니다. 메시지 토큰 검색은 소문자로 정규화합니다.
- 공백이 있는 인자는 큰따옴표 또는 작은따옴표로 묶습니다. 예를 들어 `COMMIT "Add login feature"`, `SEARCH --author="Alice Kim"`입니다. Windows 경로의 역슬래시는 그대로 입력합니다.
- `DIFF`와 `BENCHMARK`는 초기화 전에도 실행할 수 있습니다. 파일 경로는 프로그램을 실행한 폴더를 기준으로 해석됩니다.

<a id="first-read"></a>

## 처음 읽는다면 명령 한 줄부터

명령 한 줄은 [main.py](main.py)에서 입력받고 [cli.py](mini_git/cli.py)에서 해석합니다. [repository.py](mini_git/repository.py)는 저장소 상태를 관리하며 [graph.py](mini_git/graph.py)와 [index.py](mini_git/index.py)에 같은 커밋을 전달합니다. [전체 파일별 역할](#제출-파일)도 확인할 수 있습니다.

먼저 PowerShell에서 `python main.py`를 실행합니다. 아래 명령은 `mini-git>`가 보이면 한 줄씩 입력합니다. A, B는 메시지이고 실제 커밋 번호는 각각 `00000001`, `00000002`입니다.

```text
INIT "Kim"
COMMIT "A"
BRANCH feature
SWITCH feature
COMMIT "B"
SEARCH "B"
QUIT
```

| 입력 직후 | 현재 선택한 이름 | main의 끝 | feature의 끝 | 달라진 점 |
|---|---|---|---|---|
| INIT | main | 비어 있음 | 생성 전 | 작성자가 Kim이 됩니다. |
| COMMIT "A" | main | 1 | 생성 전 | 부모가 없는 첫 커밋을 만듭니다. |
| BRANCH feature | main | 1 | 1 | 새 이름도 같은 커밋을 가리킵니다. |
| SWITCH feature | feature | 1 | 1 | 다음에 갱신할 브랜치만 바뀝니다. |
| COMMIT "B" | feature | 1 | 2 | 2의 부모는 1입니다. main은 그대로입니다. |

**다섯 번째 줄이 어떻게 처리될까요?** [실행 시작점](main.py)에서 출발해 다음 순서로 링크를 엽니다.

1. [main](main.py#L19-L36)은 저장소 하나를 계속 사용합니다. 입력한 한 줄을 [execute](mini_git/cli.py#L62-L80)에 넘기면 명령은 `COMMIT`, 인자 목록은 `["B"]`가 됩니다.
2. [case "COMMIT"](mini_git/cli.py#L102-L104)에서 `repo.commit("B")`를 호출합니다. `repo`는 지금 사용 중인 저장소입니다.
3. [Repository.commit](mini_git/repository.py#L71-L76)은 [head](mini_git/repository.py#L34-L37)로 현재 브랜치의 마지막 해시를 읽습니다. 여기서는 1이므로 부모가 하나인 튜플 `("00000001",)`을 만듭니다. 첫 커밋이라면 빈 튜플 `()`을 씁니다.
4. [Repository._record](mini_git/repository.py#L54-L69)는 2를 만들고 [그래프](mini_git/graph.py#L23-L36)에 1과 2의 관계를 기록합니다. [역색인](mini_git/index.py#L20-L31)에 소문자 `b`와 작성자 `Kim`으로 2를 찾을 수 있게 등록하고 feature의 끝을 2로 옮깁니다.
5. [report_commit](mini_git/cli.py#L58-L59)이 `[feature 00000002] B`를 출력합니다. 이어서 [SEARCH](mini_git/cli.py#L131-L146)를 실행하면 `00000002`와 메시지 `B`가 나옵니다. 검색은 브랜치의 위치를 바꾸지 않습니다.

**파이썬 문법이 낯설 때**

| 코드 | 이 프로그램에서 읽는 법 |
|---|---|
| `self.branches[self.current_branch]` | 현재 이름이 feature라면 브랜치 사전에서 feature의 값을 꺼냅니다. `self`는 이 메서드를 호출한 객체입니다. |
| `str \| None` | 문자열 또는 값이 없는 상태입니다. 브랜치가 있어도 첫 커밋이 없으면 끝은 `None`입니다. |
| `@property` | 함수로 계산한 값을 `repo.head`처럼 괄호 없이 읽습니다. |
| `yield` | 결과를 하나 건네고 멈춥니다. 다음 결과를 요청하면 그 자리부터 이어갑니다. |
| `key=lambda commit: commit.author` | 두 커밋을 비교할 때 각 커밋에서 작성자 이름을 꺼냅니다. |

다음에는 [LOG의 남은 부모 수](mini_git/graph.py#L38-L55), [PATH의 거리 계산과 복원](mini_git/graph.py#L81-L114), [SEARCH의 후보 추리기와 문구 확인](mini_git/index.py#L36-L79)을 순서대로 읽어 보세요. [동료평가 답변서](docs/evaluation-answers.md)에는 각 명령의 실행 결과와 설명이 있습니다.

## 요구사항별 평가 기준

동료평가표 10~11쪽은 항목 1~4의 **세부 질문 20개**를 묶음별로 PASS/FAIL 판정하고, 항목 5에서 보너스 크레딧 부여 여부를 확인합니다. 각 질문에 답할 때 사용할 명령, 관찰값, 코드 근거와 설계 변경 예시는 [실제 동료평가 문항별 상세 답변](docs/evaluation-answers.md)에 정리했습니다.

| 평가표 순서 | 현장에서 보여줄 것 |
| --- | --- |
| 1. 기능 시연 · 6문항 | 아래 재현 예제를 새 세션에서 실행합니다. 분기별 커밋 해시, 두 부모가 먼저 나오는 로그, 동률 경로, 독립 루트의 `No path`, 작성자 검색·정렬 결과를 대조합니다. |
| 2. 구현 설명 · 5문항 | 커밋 하나가 생성될 때 `Repository._record`에서 그래프, 색인, 브랜치 포인터가 갱신되는 순서를 따라갑니다. |
| 3. 알고리즘 · 5문항 | 병합 커밋 4의 남은 부모 수가 2→1→0이 되는 과정, 목적지 기준 BFS 거리, 정렬 동률, 토큰별 해시 목록을 설명합니다. |
| 4. 설계 변경 · 4문항 | 커밋 수 10배의 비용을 추정합니다. 부모 방향 PATH라면 예제의 1→4는 끊기고 4→1은 가능합니다. 부모 우선 작성자 로그라면 준비된 커밋끼리만 작성자를 비교합니다. 난수 ID 도입 시 충돌 재시도와 테스트 재현 방법도 설명합니다. |
| 5. 보너스 | 두 부모 병합, 줄 단위 Diff, 입력 크기별 두 정렬의 실행 시간을 아래 보너스 검증과 대조합니다. |

| 구분 | 무엇을 확인하는가 | 합격 기준 |
| --- | --- | --- |
| 필수 · REPL | 대소문자가 섞인 `iNiT`, 따옴표가 있는 메시지, 잘못된 명령 뒤의 정상 명령, `quit` | 한 세션에서 계속 동작하고 잘못된 인자는 표준 오류 메시지로 처리합니다. 종료 명령에서 루프가 끝납니다. |
| 필수 · 저장소와 그래프 | 루트, 일반 커밋, 병합 커밋을 차례로 생성 | 부모 수가 0개, 1개, 2개인 사례가 확인되고 세션 안에서 커밋 해시가 중복되지 않습니다. |
| 필수 · 기본 로그 | 재현 예제의 `LOG`와 부모 관계 표 비교 | 각 부모가 모든 자식보다 먼저 출력됩니다. 각 레코드에서 해시, 작성자, 타임스탬프, 메시지를 읽을 수 있습니다. |
| 필수 · 최단 경로 | 길이가 같은 경로 두 개, 끊긴 이력, 동일 시작점과 목적지 | 각각 사전순 최솟값, `No path`, 해시 하나를 출력합니다. |
| 필수 · 조상 | 두 갈래가 루트를 공유하는 병합 커밋과 루트 조회 | 병합의 조상 세 개가 중복 없이 나오고, 루트는 `No ancestors`를 출력합니다. |
| 필수 · 역색인 | `SEARCH "LOGIN FEATURE"`, `SEARCH --author="Ada Lee"` | 키워드는 1건, 작성자는 2건을 찾습니다. 두 검색은 각각 토큰·작성자 색인의 해시 목록으로 후보를 얻습니다. |
| 필수 · 직접 정렬 | 날짜와 작성자 로그 결과 비교 | 비교 키가 바뀌면 순서가 바뀝니다. 작성자가 같은 두 커밋은 생성 순서를 유지합니다. |
| 보너스 · 병합 | `MERGE feature` 이후 두 브랜치와 `ANCESTORS` 비교 | 병합의 두 부모가 모두 조상에 들어가고 `main` 포인터가 새 커밋으로 이동합니다. |
| 보너스 · 줄 비교 | 공통 줄 한 개와 달라진 줄 한 개가 있는 파일 비교 | 공통, 삭제, 추가를 각각 `  `, `- `, `+ `로 구분합니다. |
| 보너스 · 성능 비교 | `BENCHMARK 250 1000 2500` | 크기별로 두 알고리즘의 5회 실행 시간 중앙값을 밀리초로 출력합니다. |

## 재현 예제

### 복사해 실행할 명령

새로 실행한 `python main.py`에 다음을 그대로 입력합니다. `island`는 첫 커밋 전에 만들기 때문에 나중에 독립 루트가 생깁니다. `INIT` 재호출로 작성자를 바꾸면서 같은 저장소에서 날짜 정렬과 작성자 정렬을 비교합니다.

```text
iNiT "Alice Kim"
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
log
path 00000001 00000004
path 00000002 00000003
ancestors 00000004
ancestors 00000001
search "LOGIN FEATURE"
search --author="Ada Lee"
search "feature login"
log --sort-by=date
log --sort-by=author
switch island
commit "Independent root"
path 00000001 00000005
path 00000005 00000005
quit
```

### 생성된 커밋 이력

실선은 자식에서 부모로 향하는 간선입니다. 점선은 예제 종료 직전의 브랜치 포인터입니다. 마지막에 선택된 브랜치는 `island`입니다.

```mermaid
flowchart LR
    main["main"] -.-> c4["00000004 · Merge feature"]
    feature["feature"] -.-> c2["00000002 · Add login feature"]
    island["island"] -.-> c5["00000005 · Independent root"]
    c4 --> c3["00000003 · Add payment feature"]
    c4 --> c2
    c3 --> c1["00000001 · Initial commit"]
    c2 --> c1
```

| 해시 | 작성자 | 부모 목록 | 메시지 |
| --- | --- | --- | --- |
| `00000001` | Alice Kim | 빈 목록 | Initial commit |
| `00000002` | Bora Park | `00000001` | Add login feature |
| `00000003` | Ada Lee | `00000001` | Add payment feature |
| `00000004` | Ada Lee | `00000003`, `00000002` | Merge branch 'feature' |
| `00000005` | Ada Lee | 빈 목록 | Independent root |

### 핵심 출력 대조

| 명령 | 확인할 결과 |
| --- | --- |
| `LOG` (병합 직후) | `00000001 → 00000002 → 00000003 → 00000004` 순서로 커밋 4개 |
| `PATH 00000001 00000004` | 두 경로 모두 2간선입니다. `00000002`와 `00000003` 중 `00000002`가 앞서므로 `1 → 2 → 4` |
| `PATH 00000002 00000003` | 루트 1 또는 병합 커밋 4를 거칠 수 있습니다. 사전순으로 앞서는 `2 → 1 → 3` |
| `ANCESTORS 00000004` | `00000003, 00000001, 00000002`. 두 갈래가 공유하는 루트는 1회만 표시 |
| `SEARCH "LOGIN FEATURE"` | `00000002` |
| `SEARCH --author="Ada Lee"` | `00000003, 00000004`. 이 명령 시점의 Ada Lee 커밋 두 건 |
| `SEARCH "feature login"` | `No matches`. 메시지 속 토큰 순서와 다름 |
| `LOG --sort-by=date` | 이 실행에서 `00000001, 00000002, 00000003, 00000004` |
| `LOG --sort-by=author` | `00000003, 00000004, 00000001, 00000002`. 먼저 표시되는 Ada Lee의 두 커밋은 생성 순서 |
| `PATH 00000001 00000005` | `No path`. 두 해시가 모두 존재하고 그래프는 서로 끊겨 있음 |
| `PATH 00000005 00000005` | `Path: 00000005`. 간선 0개 |

<details>
<summary>실제 CLI 실행 기록 전체 보기</summary>

실행 시점마다 달라지는 UTC 타임스탬프만 `<UTC 시각>`으로 표시했습니다. 실제 출력은 `2026-12-08 09:00:00.123456+00:00`과 같은 형식입니다.

```text
mini-git> iNiT "Alice Kim"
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
mini-git> log
commit 00000001 (Alice Kim, <UTC 시각>)
Initial commit
commit 00000002 (Bora Park, <UTC 시각>)
Add login feature
commit 00000003 (Ada Lee, <UTC 시각>)
Add payment feature
commit 00000004 (Ada Lee, <UTC 시각>)
Merge branch 'feature'
mini-git> path 00000001 00000004
Path: 00000001 -> 00000002 -> 00000004
mini-git> path 00000002 00000003
Path: 00000002 -> 00000001 -> 00000003
mini-git> ancestors 00000004
Ancestors: 00000003, 00000001, 00000002
mini-git> ancestors 00000001
No ancestors
mini-git> search "LOGIN FEATURE"
commit 00000002 (Bora Park, <UTC 시각>)
Add login feature
mini-git> search --author="Ada Lee"
commit 00000003 (Ada Lee, <UTC 시각>)
Add payment feature
commit 00000004 (Ada Lee, <UTC 시각>)
Merge branch 'feature'
mini-git> search "feature login"
No matches
mini-git> log --sort-by=date
commit 00000001 (Alice Kim, <UTC 시각>)
Initial commit
commit 00000002 (Bora Park, <UTC 시각>)
Add login feature
commit 00000003 (Ada Lee, <UTC 시각>)
Add payment feature
commit 00000004 (Ada Lee, <UTC 시각>)
Merge branch 'feature'
mini-git> log --sort-by=author
commit 00000003 (Ada Lee, <UTC 시각>)
Add payment feature
commit 00000004 (Ada Lee, <UTC 시각>)
Merge branch 'feature'
commit 00000001 (Alice Kim, <UTC 시각>)
Initial commit
commit 00000002 (Bora Park, <UTC 시각>)
Add login feature
mini-git> switch island
Switched to branch: island
mini-git> commit "Independent root"
[island 00000005] Independent root
mini-git> path 00000001 00000005
No path
mini-git> path 00000005 00000005
Path: 00000005
mini-git> quit
```

</details>

### 오류와 빈 결과

아래 기록은 새 세션에서 실행했습니다. 닫히지 않은 따옴표 다음의 정상 커밋이 `00000001`인 것으로 오류 복구를 확인할 수 있습니다.

<details>
<summary>오류 처리 실행 기록 보기</summary>

```text
mini-git> log
Repository not initialized
mini-git> init "Reviewer"
Initialized repository.
Current branch: main
Current user: Reviewer
mini-git> log
No commits
mini-git> commit "unterminated
Invalid args
mini-git> commit "first"
[main 00000001] first
mini-git> branch main
Branch already exists: main
mini-git> switch missing
Unknown branch: missing
mini-git> path 00000001 deadbeef
Unknown commit: deadbeef
mini-git> ancestors deadbeef
Unknown commit: deadbeef
mini-git> search --author=
Invalid args
mini-git> log --sort-by=message
Invalid args
mini-git> merge main
Cannot merge identical tips
mini-git> exit
```

</details>

## 구현과 복잡도

### 커밋 레코드와 DAG

| 상태 | 표현 | 의미 |
| --- | --- | --- |
| 커밋 레코드 | `Commit(hash, message, author, timestamp, parents)` | 생성 후 필드가 고정되는 메타데이터입니다. 부모는 해시의 튜플입니다. |
| 정점 조회 | `dict[hash, Commit]` | 주어진 해시의 커밋을 평균 `O(1)`에 찾습니다. |
| 역방향 간선 | `dict[parent_hash, list[child_hash]]` | 자식을 찾을 때 모든 커밋을 검사하는 대신 인접 자식 목록을 읽습니다. |
| 브랜치와 HEAD | `dict[branch_name, hash 또는 None]`과 현재 브랜치명 | 브랜치는 끝 커밋의 포인터입니다. `SWITCH`는 선택된 브랜치를 바꾸며 `COMMIT`은 해당 브랜치의 포인터를 옮깁니다. |
| 해시 발급 | 1부터 증가하는 카운터를 최소 8자리 16진수로 표현 | 메시지와 작성자가 같아도 ID가 다릅니다. 해시의 유일성 범위는 실행 세션입니다. |

`CommitGraph.add`는 부모가 이미 존재하는지 확인한 뒤 새 노드를 추가합니다. 모든 부모 방향 간선이 생성 순서상 더 앞선 정점으로 향하고, 이미 기록한 부모는 고정됩니다. 그러므로 부모를 따라가면서 시작점에 되돌아올 수 없어 **DAG(방향성 비순환 그래프)**가 유지됩니다. UTC 시각이 겹치거나 시스템 시계가 조정되어도 이 성질은 생성 순서를 기준으로 성립합니다. [그래프와 커밋 정의](mini_git/models.py#L14) · [저장소 구현](mini_git/repository.py#L14)

### 부모 우선 로그, 최단 경로, 조상

**기본 로그는 Kahn 위상 정렬을 사용합니다.** 커밋마다 아직 출력하지 않은 부모 수를 기록합니다. 부모 수가 0인 커밋을 큐에서 꺼내고, 각 자식의 남은 부모 수를 1 줄입니다. 자식은 남은 부모 수가 0일 때 큐에 들어갑니다. 예제의 병합 커밋은 `00000003`과 `00000002`가 모두 출력된 후에 후보가 됩니다. [위상 순서 구현](mini_git/graph.py#L38)

**최단 경로는 목적지에서 BFS로 계산합니다.** 부모와 자식 양쪽을 이웃으로 두면 모든 간선 비용이 1입니다. BFS가 이웃을 처음 방문해 기록한 거리는 곧 목적지까지의 최소 간선 수입니다. 출발점부터 이 거리를 정확히 1 줄이는 이웃 중 `해시 + "->"`가 가장 작은 쪽을 고릅니다. 같은 접두사를 공유하는 최단 경로는 처음 갈라지는 해시 조각에서 사전순이 결정됩니다. 전체 경로를 열거하지 않고도 동률 조건을 충족합니다. [최단 경로 구현](mini_git/graph.py#L81)

**조상은 반복형 DFS로 탐색합니다.** 시작 커밋에서 부모 방향만 따라갑니다. 스택에 넣는 순간 방문 집합에 기록해, 두 경로가 같은 조상에 합류해도 한 번만 방문합니다. 시작점은 조상 출력에서 제외합니다. [조상 탐색 구현](mini_git/graph.py#L57)

| 연산 | 시간 | 그래프 외 추가 공간 |
| --- | --- | --- |
| 기본 `LOG` | `O(V + E)` | `O(V)` |
| `PATH` | `O(V_c + E_c)` | `O(V_c)` |
| `ANCESTORS` | `O(V_r + E_r)` | `O(V_r)` |

`V`, `E`는 전체 정점과 부모 간선 수입니다. 아래 첨자 `c`는 목적지와 연결된 성분, `r`은 시작점에서 부모 방향으로 도달하는 범위를 가리킵니다. 정점과 부모·자식 목록을 담는 연결 구조는 `O(V + E)` 공간을 사용합니다.

### 역색인으로 조회 범위 줄이기

`InvertedIndex`는 커밋을 기록할 때 메시지에 `lower().split()`을 적용하고, 각 토큰과 작성자에 커밋 해시를 등록합니다. 내부 딕셔너리는 해시 중복을 제거하고 삽입 순서대로 결과를 제공합니다. 구두점은 토큰에 남으므로 `login`과 `login,`은 각각 조회합니다.

```text
토큰  add      -> [00000002, 00000003]
토큰  login    -> [00000002]
작성자 Ada Lee  -> [00000003, 00000004]
```

단일 토큰이나 정확한 작성자명은 결과가 `k`건일 때 평균 `O(1 + k)`에 조회하고 출력합니다. 메시지 순회 검색은 요청마다 모든 커밋의 메시지를 읽습니다. 구문 검색은 가장 짧은 해시 목록부터 다른 목록에 공통으로 들어 있는 후보만 골라 원문 토큰의 순서와 연속성을 검사합니다. 서로 다른 질의 토큰 수가 `r`, 가장 짧은 목록의 길이가 `s`이면 후보 교집합 비용은 평균 `O(r × s)`이며 후보의 토큰 분해·구문 검사 비용이 추가됩니다. [역색인 구현](mini_git/index.py#L11)

### 날짜·작성자 정렬과 안정성

옵션을 붙인 `LOG`는 날짜 또는 작성자라는 단일 키의 오름차순을 따릅니다. 예제에서 Ada Lee의 자식 커밋이 Alice Kim의 부모 커밋보다 앞서는 것은 작성자 키를 우선하기 때문입니다. 작성자 비교에는 Python의 문자열 순서를 적용합니다.

| 직접 구현한 정렬 | 안정성 근거 | 최선 | 평균·최악 | 추가 공간 |
| --- | --- | --- | --- | --- |
| 병합 정렬 | 폭 1인 구간부터 둘씩 합칩니다. 키가 같으면 왼쪽 원소를 먼저 가져옵니다. | `O(n log n)` | `O(n log n)` | `O(n)` |
| 삽입 정렬 | 정렬된 앞부분에서 현재 키보다 큰 원소만 오른쪽으로 이동시킵니다. | `O(n)` | `O(n²)` | 결과 복사본 `O(n)`, 이동에 필요한 공간 `O(1)` |

기본 LOG는 위상 정렬을 사용합니다. [날짜순과 작성자순 LOG](mini_git/repository.py#L88-L95)는 모두 병합 정렬을 호출하며 비교 키만 달라집니다. [BENCHMARK](mini_git/benchmark.py#L11-L35)는 두 정렬의 실행 시간을 비교하고 삽입 정렬로 각 측정값의 중앙값을 구합니다. 정렬은 직접 작성한 함수에서 수행하고, 그래프 탐색은 표준 자료형과 큐로 수행합니다. [병합 정렬](mini_git/sorting.py#L12) · [삽입 정렬](mini_git/sorting.py#L47)

## 보너스 검증

### MERGE의 부모 순서와 브랜치 상태

재현 예제의 `MERGE feature` 직전에는 `main → 00000003`, `feature → 00000002`입니다. 병합 커밋 `00000004`의 부모 목록은 `(00000003, 00000002)`이고, 이후 `main → 00000004`, `feature → 00000002`입니다. 두 끝이 서로 다르면 한쪽이 다른 쪽의 조상인 경우에도 두 부모로 된 커밋을 생성합니다. 어느 쪽의 끝 커밋이 비어 있으면 `Cannot merge without two commits`, 양쪽이 같으면 `Cannot merge identical tips`가 표시됩니다.

### DIFF의 줄 단위 비교

프로그램을 실행할 폴더에 UTF-8 파일 두 개를 만듭니다. `before file.txt`에는 `keep`과 `old`를 각각 한 줄에 씁니다. `after file.txt`에는 `keep`과 `new`를 씁니다.

```text
mini-git> diff "before file.txt" "after file.txt"
  keep
- old
+ new
```

**최장 공통 부분 수열(LCS)**의 동적 계획법을 사용합니다. 두 위치의 줄이 같으면 그 줄을 공통으로 두고, 다르면 어느 쪽 줄을 건너뛸 때 남은 공통 줄을 더 많이 살리는지 표에서 확인합니다. 최적의 길이가 같은 두 선택에서는 삭제를 먼저 출력합니다. 두 입력의 줄 수가 `m`, `n`이면 시간과 표의 공간은 `O((m + 1)(n + 1))`입니다. UTF-8 BOM을 허용하며 CRLF·LF와 마지막 줄바꿈 유무는 줄 내용 비교에서 동일하게 처리합니다. [줄 비교 구현](mini_git/diff.py#L11)

### 입력 크기별 정렬 성능

`BENCHMARK 250 1000 2500`은 고정 시드로 정수 목록을 생성합니다. 같은 입력을 각 정렬에 주고, 복사본 생성 시간을 포함해 5회 측정한 중앙값을 출력합니다. 두 정렬 결과가 서로 같은지도 확인합니다.

| 입력 크기 (개) | 병합 정렬 (ms) | 삽입 정렬 (ms) |
| ---: | ---: | ---: |
| 250 | 0.274 | 1.093 |
| 1,000 | 1.551 | 22.548 |
| 2,500 | 4.407 | 132.973 |

Windows, Python 3.12.10에서 얻은 한 번의 측정입니다. 이 입력에서 크기가 10배일 때 병합 정렬은 약 16배, 삽입 정렬은 약 122배의 시간이 들었습니다. 거의 정렬된 입력에서는 삽입 정렬의 이동 횟수가 줄 수 있으며, 측정값은 환경에 따라 달라집니다. [측정 구현](mini_git/benchmark.py#L11)

## 테스트 및 개발 이력

### 검증 결과

저장소 루트에서 아래 명령을 실행하면 표준 라이브러리만으로 동료평가 테스트를 재현할 수 있습니다. Windows와 Python **3.12.10**에서 실행한 결과는 **18개 통과** (기능 13개, 데모 5개)입니다. Python 3.10에 대해서는 문법 호환성을 검사했습니다.

```sh
python -B -m unittest discover -s tests -v
```

### 리뷰에서 재현한 검색 오류

새 세션에서 아래 순서로 실행합니다. 첫 커밋의 메시지에는 옵션처럼 보이는 토큰이 들어 있고, 두 번째 커밋의 작성자 이름은 Bob입니다.

```text
init Ada
commit "tag --author=Bob"
init Bob
commit "other"
search "--author=Bob"
search --author="Bob"
quit
```

| 조회 | 수정 전 해시 | 수정 후 해시 | 판정 근거 |
| --- | --- | --- | --- |
| `search "--author=Bob"` | `00000002` | `00000001` | 인자 전체를 따옴표로 감쌌으므로 메시지에서 해당 토큰을 찾습니다. |
| `search --author="Bob"` | `00000002` | `00000002` | 옵션 접두사가 따옴표 밖에 있으므로 작성자 색인에서 Bob을 찾습니다. |

기존 파서는 따옴표를 제거한 값으로 작성자 옵션을 판별하여 두 조회를 모두 Bob의 작성 이력으로 처리했습니다. 수정한 파서는 원래 입력으로 옵션을 식별하고, 검색 값에는 따옴표를 해석한 문자열을 사용합니다. 회귀 테스트는 두 명령을 같은 세션에서 실행해 각각의 결과 해시를 확인합니다.

### 나머지 요구사항의 검증 범위

| 확인 범위 | 확인한 조건 |
| --- | --- |
| 정상 CLI 흐름과 오류 복구 | 대소문자·따옴표 파싱, 한글 이름, 브랜치 전환, 검색과 두 정렬, 오류 후 다음 커밋, 종료를 엔트리 포인트에서 검사 |
| 그래프와 병합 | 부모가 0·1·2개인 사례, 대상 브랜치의 포인터 유지, 부모 우선 순서, 반복 `INIT` 후 이력과 작성자 색인 검사 |
| 최단 경로의 동률 | 10개 정점으로 구성한 그래프 40개에서 모든 출발·도착 조합 4,000건을 별도로 열거한 최단 경로와 대조 |
| 긴 이력 | 1,301개 커밋의 로그, 최단 경로, 전체 조상 계산 |
| 검색과 정렬 | 문구 순서와 반복 토큰, 후보 해시만 조회하는지, 키가 같은 항목의 안정성과 원본 유지 검사 |
| Diff와 벤치마크 | 파일 예제와 줄 목록 60쌍에서 입력 양쪽 복원·최소 편집 수를 확인, 벤치마크 크기별 출력 확인 |
| 구현 제약 | Python 3.10 문법 및 금지된 표준 정렬 API 호출 여부 검사 |

### 사전평가 피드백과 추가 시연

**AI 사전평가 결과** — 2026-12-08 19:28:29 기준 **18/18 통과(100%)**. 아래는 평가에서 제안한 경계 사례와 확장 방향을 동료평가에서 설명하기 위한 보충 자료입니다.

#### 첫 커밋 전의 HEAD와 해시

`INIT Alice` 직후 HEAD는 `main`을 선택하고, 브랜치 맵은 `{"main": None}`입니다. 여기서 `None`은 아직 끝 커밋이 없다는 뜻입니다. 이때 `BRANCH island`를 입력하면 `island`도 현재 끝 값인 `None`을 복사합니다. 이어서 `COMMIT root`를 하면 `main`만 첫 커밋을 가리킵니다. 이후 `SWITCH island`에서 만드는 첫 커밋은 독립 루트입니다.

새 세션에서는 카운터가 1부터 다시 시작합니다. 같은 순서로 커밋하면 테스트에서 같은 ID를 재현할 수 있지만, 서로 다른 저장소에서도 같은 ID가 나올 수 있습니다. 무작위 그래프를 비교하는 테스트에는 고정 시드를 사용합니다. 여러 저장소의 이력을 합치는 확장에서는 외부 ID 발급기를 주입하거나, 직렬화 규칙을 고정한 커밋 내용과 부모 ID로 해시를 계산하고 충돌을 검사하는 방식을 고려할 수 있습니다.

#### 연속 병합에서의 출력 순서

새 세션에 다음 명령을 입력합니다. 두 번째 병합 직전의 끝은 `main=4`, `feature=5`입니다. 아래 설명에서는 해시 앞의 0을 생략했습니다.

```text
init Alice
commit root
branch feature
switch feature
commit F1
switch main
commit M1
merge feature
switch feature
commit F2
switch main
merge feature
log
ancestors 00000006
path 00000001 00000004
quit
```

| 관찰 대상 | 결과 | 이유 |
| --- | --- | --- |
| 기본 로그 | `1, 2, 3, 5, 4, 6` | 초기 루트와 각 자식 목록은 등록 순서로 읽고, 준비된 커밋은 FIFO로 꺼냅니다. 2를 처리할 때 5가 준비되고, 3을 처리해야 4가 준비됩니다. 따라서 5가 먼저 나옵니다. |
| 6의 조상 | `4, 3, 1, 2, 5` | 반복형 DFS에서 스택에서 꺼낸 순서입니다. 부모 목록을 역순으로 넣어 첫 부모부터 꺼내고, 방문 집합으로 공통 조상의 중복을 막습니다. |
| 1에서 4까지 | `1 → 2 → 4` | `1 → 3 → 4`도 두 간선입니다. 두 경로가 처음 달라지는 자리에서 `00000002`가 `00000003`보다 앞섭니다. |

`_neighbors`는 부모와 자식을 하나의 이웃 순회로 제공합니다. PATH의 거리 계산과 경로 복원이 같은 간선 정의를 사용합니다. 목적지와 연결된 커밋이 100만 개라면 현재 BFS는 그 성분을 끝까지 탐색해 거리 맵에 100만 항목을 보관합니다. 큐의 최대 크기는 같은 거리 부근에 모인 정점 수에 영향을 받습니다.

**순환 시도와 예외.** 새 해시 `X`가 자기 자신을 부모로 지정하면 부모 조회 시 `CommandError("Unknown commit: X")`가 발생합니다. 기존 해시 `X`를 새 부모로 다시 등록하려 하면 중복 검사에서 `ValueError("Duplicate commit: X")`가 발생합니다. 이 검증은 그래프에 정점을 넣기 전에 이뤄집니다.

#### 검색 문법과 정렬 동률

| 입력 또는 조건 | 평가 때 확인할 결과 |
| --- | --- |
| `SEARCH --author="Ada Lee"` / `SEARCH --author=Ada Lee` | 첫 입력은 작성자명 전체를 조회합니다. 둘째는 인자가 두 개로 나뉘어 `Invalid args`입니다. |
| `SEARCH "--author=Bob"` / `SEARCH "login feature"` | 인자 전체를 따옴표로 감싸면 메시지 토큰이나 연속 구문을 찾습니다. |
| 메시지 `Fix login, today` | `SEARCH login,`은 일치하고 `SEARCH login`은 일치하지 않습니다. 구두점을 무시하도록 확장하면 색인 작성과 질의에 같은 정규화를 적용하고 기존 색인을 재구축해야 합니다. |
| 날짜 키 동률 / 작성자 키 동률 | 두 경우 모두 원래의 커밋 등록 순서를 보존합니다. 그래프 제약에 따라 준비된 순서로 처리하는 기본 LOG의 FIFO 규칙과 구분됩니다. |

#### 규모가 커질 때의 설계 선택

- **색인 자료구조.** 현재 해시 목록은 삽입 순서를 보존하는 딕셔너리여서 포함 여부를 평균 `O(1)`에 검사합니다. 리스트로 저장하면 키별 딕셔너리의 공간 부담을 줄일 수 있지만 일반적인 포함 검사는 목록 길이에 비례합니다.
- **대량 삽입.** 현재는 커밋 직후 검색 결과에 반영합니다. 일괄 가져오기에서는 임시 색인에 묶어서 기록하고 완성된 색인을 한 번에 공개할 수 있습니다. 백그라운드 갱신을 택하면 마지막으로 색인한 커밋 위치를 저장해 장애 후 재개하고, 검색 결과에 반영된 범위를 표시해야 합니다.
- **분산 저장.** 여러 저장소로 늘어날 때는 저장소 ID를 기준으로 그래프와 색인을 함께 분할하면 한 저장소의 경로 탐색을 같은 샤드 안에서 처리할 수 있습니다. 저장소 전체를 가로지르는 작성자 검색이 필요해지면 별도 역색인에 `(저장소 ID, 커밋 ID)`를 기록하고 각 샤드의 갱신 시점을 추적하는 방식으로 확장할 수 있습니다.

### GitHub 저장소 변경 이력

이 표는 제출 저장소의 변경 이력입니다. 시연에서 나오는 `00000001` 등의 ID는 Mini Git 세션에서 발급된 값입니다.

| 날짜 | 단계 | 변경 내용 | 확인 위치 |
| --- | --- | --- | --- |
| 2026-12-08 | 최초 제출 | 단일 Python 엔트리 포인트, 초기 실행 가이드, 동료평가 Markdown을 추가했습니다. 필수 기능과 병합·Diff·성능 비교를 포함합니다. | [커밋 `22b4117`](https://github.com/hollith7-web/mini-git/commit/22b41170b87f7384e51e81e1bf9e7f850a4df130) |
| 2026-12-08 | 평가용 README 개정 | 요구사항과 확인 기준을 연결하고, 분기부터 끊긴 이력까지의 CLI 실행 기록, 설계 근거, 복잡도, 테스트 결과를 보강했습니다. | [커밋 `51b2992`](https://github.com/hollith7-web/mini-git/commit/51b2992) |
| 2026-12-08 | 과제 대조 리뷰 및 수정 | 기존 12개 검증을 저장소에 포함하고, 옵션 형태의 키워드 검색 오류를 재현한 테스트를 추가했습니다. 수정 전에는 13개 중 1개가 실패했고 수정 후에는 13개가 통과했습니다. | [리뷰 테스트](tests/test_mini_git.py) · [커밋 이력](https://github.com/hollith7-web/mini-git/commits/main/) |
| 2026-12-08 | AI 사전평가 후 보강 | 18개 항목의 통과 결과를 기록하고, 연속 병합의 출력 순서와 검색 경계 사례, 색인 확장 시 고려사항 및 함수 입출력 설명을 추가했습니다. | [커밋 이력](https://github.com/hollith7-web/mini-git/commits/main/) |
| 2026-12-17 | 초보자를 위한 코드 정리 | 탐색, 문구 검색, 정렬, 명령 처리를 단계별로 풀었습니다. 기존 테스트 13개가 통과했고 데모 9개의 출력은 시각과 측정값을 제외하고 이전과 같았습니다. | [코드 변경](https://github.com/hollith7-web/mini-git/commit/2654519120657e6fd40c6a6f8e9f87c5078aa2bd) · [읽는 순서](#first-read) |
| 2026-12-17 | 기능별 모듈 분리 | 실행 방법과 기존 import를 유지하고 기능을 8개 모듈로 분리했습니다. Python 3.10 문법과 정렬 제한 검사를 모든 모듈로 확대했습니다. | [변경 코드](https://github.com/hollith7-web/mini-git/commit/36c2ef5d28064d186d32e20258a767ccad0f2c4b) |
| 2026-12-17 | 문항별 데모 | 23개 문항의 실행 명령과 출력 예시를 추가하고 원본 CLI 시연은 --raw로 보존했습니다. | [데모 테스트](tests/test_demo.py) |
| 2026-12-17 | 시연 가독성 개선 | 23문항 모두 기본 실행에서 명령과 전체 응답을 표시하고 내부 상태와 제안 실험을 --explain으로 분리했습니다. | [시연 도구](demo.py) |

로컬 저장소에서 이력을 순서대로 확인할 수 있습니다.

```sh
git log --reverse --date=short --format="%h %ad %s"
```

### 제출 파일

| 파일 | 역할 |
| --- | --- |
| [main.py](main.py) | 실행 시작점. 한 세션의 저장소를 만들고 명령을 반복해서 입력받습니다. |
| [cli.py](mini_git/cli.py) | 입력 해석, 인자 검사, 명령별 호출 및 결과 출력 |
| [models.py](mini_git/models.py) | 커밋의 필드와 입력 오류 타입 |
| [repository.py](mini_git/repository.py) | 현재 브랜치와 작성자 관리, 커밋·병합 저장 및 LOG 방식 선택 |
| [graph.py](mini_git/graph.py) | 커밋과 부모·자식 관계, 위상 정렬, 최단 경로, 조상 탐색 |
| [index.py](mini_git/index.py) | 키워드와 작성자 역색인, 연속 문구 검색 |
| [sorting.py](mini_git/sorting.py) | 직접 구현한 병합 정렬과 삽입 정렬 |
| [diff.py](mini_git/diff.py) | 두 텍스트 파일의 줄 비교 |
| [benchmark.py](mini_git/benchmark.py) | 같은 입력에 대한 두 정렬의 실행 시간 측정 |
| [review](review) | 문항별 화면과 저장소 상태 비교 |
| [tests/test_demo.py](tests/test_demo.py) | 전체 23문항, 원본 CLI 모드, 단계별 진행과 종료 검사 |
| [demo.py](demo.py) | PowerShell에서 문항별 실제 실행을 재현하는 시연 도구 |
| [README.md](README.md) | 실행과 제출 평가 기준, 재현 기록, 구현 분석, 결과와 이력 |
| [docs/evaluation-answers.md](docs/evaluation-answers.md) | 문항별 발표 답변, 문장에서 바로 여는 코드 근거, 실행 기록 |
| [docs/peer-review.md](docs/peer-review.md) | 동료평가 발표 준비용 상세 개념과 예상 질문·답변 14개 |
| [tests/test_mini_git.py](tests/test_mini_git.py) | CLI, 그래프, 역색인, 정렬, Diff, 구현 제약을 검증하는 테스트 13개 |

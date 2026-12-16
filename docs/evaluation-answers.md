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

**이미 파일을 받았다면** Windows 파일 탐색기에서 `main.py`, `demo.py`, `README.md`, `docs`, `tests`가 함께 보이는 폴더를 엽니다. 탐색기 주소 표시줄에 `powershell`을 입력하고 Enter를 누르면 그 폴더에서 PowerShell이 열립니다. 이 문서가 들어 있는 `docs` 폴더를 열었다면 한 단계 위로 올라가세요.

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

## 문항별 답변 활용법

**실행 기록 읽는 법** — 2026년 12월 16일 실행한 예시입니다. 커밋 시각은 UTC로 표시되고 정렬 측정값은 실행마다 달라집니다. 항목 1과 보너스는 실제 시연 화면을, 항목 2~4는 같은 구현을 PowerShell에서 직접 호출해 얻은 관찰값을 실었습니다. 각 명령은 저장소 루트에서 독립적으로 실행할 수 있습니다. 항목 4의 가정에 따른 변화는 예상 결과로 표시했습니다.

구현 설명 중에는 저장소와 색인에 `1-2`와 `1-6`, 위상 정렬에 `1-3`, BFS에 `1-4`, 조상 탐색에 `1-5`를 다시 실행하면 됩니다. 항목 4는 현재 실행 결과를 기준으로 제안한 변경의 예상 결과를 설명합니다.

평가표의 10~11쪽 순서에 맞춰 질문의 요지를 옮겼습니다. 항목 1~4는 각각 6·5·5·4문항이고, 항목 5는 보너스 크레딧입니다. 답변의 숫자 1~5는 CLI 해시에서 앞의 0을 뺀 값입니다. 명령에는 전체 해시를 입력합니다. 실습은 [README의 복사용 명령과 전체 출력](../README.md#재현-예제)을 사용합니다.

**공통 사례.** Alice가 루트 1을 만들고, Bora가 feature에서 2를, Ada가 main에서 3을 만듭니다. 2와 3의 부모는 1입니다. main에서 feature를 병합해 만든 4의 부모는 순서대로 3과 2입니다. 첫 커밋 전에 분기한 island에서는 독립 루트 5가 생깁니다. 검색과 정렬 시연은 4를 만든 직후에 합니다.

각 질문 아래의 **구현 코드**와 **테스트** 링크를 누르면 GitHub에서 해당 줄이 강조됩니다. 링크는 검토한 소스 버전으로 고정했습니다. 접힌 코드 블록을 열면 이 페이지에서도 핵심 구문을 볼 수 있습니다.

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

첫 log의 오류는 초기화 전 상태를 보여 줍니다. 같은 명령이 초기화 직후에는 No commits로, 첫 커밋 뒤에는 Alice Kim의 기록 한 건으로 바뀝니다.

초기화 전 오류 → main과 Alice Kim 설정 → 빈 로그 → 첫 커밋 순서로 확인합니다.

[구현 코드 L216–226](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L216-L226) · [테스트 L74–92](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L74-L92)

**답변.** 새 세션에서 `init "Alice Kim"`을 실행하면 `Current branch: main`, `Current user: Alice Kim`이 표시됩니다. 내부 상태는 `current_branch == "main"`, `branches["main"] is None`입니다. 브랜치는 이미 선택돼 있고 첫 커밋을 기다리는 상태입니다. 이때 `log`는 `No commits`입니다.

**후속 확인.** 첫 커밋의 부모 튜플은 비어 있고 작성자는 Alice Kim입니다. 이후 `init "Ada Lee"`를 실행하면 다음 커밋부터 작성자가 바뀝니다. 기존 커밋의 작성자는 생성 당시 값으로 유지됩니다.

**추가 설명.** 초기화 전후에 같은 LOG를 실행해 보세요. 처음에는 `Repository not initialized`, 초기화 직후에는 `No commits`가 나옵니다. 첫 상태는 저장소 명령을 실행할 수 없고, 둘째 상태는 유효한 저장소에 기록이 0건인 상태입니다. `init`의 반환값은 첫 호출이면 True, 재호출이면 False여서 CLI가 초기화와 작성자 변경을 구분합니다.

<details>
<summary>현재 코드 펼치기 · main.py 216–226행</summary>

```python
def init(self, author: str) -> bool:
    """Create main on first use and set the author for future commits."""
    first_init = self.author is None
    if first_init:
        self.branches["main"] = None
    self.author = author
    return first_init

@property
def head(self) -> str | None:
    return self.branches[self.current_branch]
```

</details>

### 1-2. BRANCH, SWITCH 후 COMMIT은 선택한 브랜치에 반영되는가?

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

두 커밋의 출력 앞부분이 각각 [feature 00000002]와 [main 00000003]입니다. 두 ANCESTORS 결과가 모두 1이므로 3은 2에서 이어진 커밋이 아니라 1에서 갈라진 커밋입니다.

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

[구현 코드 L233–255](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L233-L255) · [테스트 L93–112](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L93-L112)

**답변.** 1에서 `branch feature`를 실행하면 main과 feature가 모두 1을 가리킵니다. HEAD는 main입니다. `switch feature` 후 커밋하면 출력은 `[feature 00000002] Add login feature`이고 feature만 2로 이동합니다. main으로 돌아와 만든 3의 부모가 여전히 1이라는 점이 두 포인터의 독립성을 보여줍니다.

**판정 포인트.** 2와 3 사이의 경로는 `2 → 1 → 3`입니다. 브랜치를 만들 때 커밋을 복제했다면 이 공통 부모 관계를 그대로 설명할 수 없습니다.

**추가 설명.** 브랜치별 끝을 차례로 적으면 `(main, feature) = (1, 1) → (1, 2) → (3, 2) → (4, 2)`입니다. SWITCH 자체는 두 값 모두 보존합니다. 존재하지 않는 이름으로 전환을 시도하면 이름 확인 단계에서 예외가 발생하므로 다음 커밋은 직전 브랜치에 기록됩니다.

<details>
<summary>현재 코드 펼치기 · main.py 233–240행</summary>

```python
def branch(self, name: str) -> None:
    if name in self.branches:
        raise CommandError(f"Branch already exists: {name}")
    self.branches[name] = self.head

def switch(self, name: str) -> None:
    self._branch_tip(name)
    self.current_branch = name
```

</details>

### 1-3. LOG에서 부모가 항상 자식보다 먼저 나오는가?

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

LOG에서 Update login(5)이 첫 병합(4)보다 앞에 나옵니다. 2를 출력한 뒤 5는 준비되지만 4는 아직 3을 기다립니다. 마지막 6의 조상은 4, 3, 1, 2, 5로 총 다섯 개입니다.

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

[구현 코드 L61–74](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L61-L74) · [테스트 L139–151](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L139-L151)

**답변.** 병합 직후 `log`의 해시 순서는 1, 2, 3, 4입니다. 부모 관계마다 위치를 대조합니다. 1이 2와 3보다 앞서고, 2와 3이 모두 4보다 앞섭니다. 각 커밋의 작성자·시각·메시지도 함께 출력됩니다.

**추가 확인.** 번호 증가순 출력과 구분하려면 README의 연속 병합 예제를 씁니다. 여기서는 5가 4보다 먼저 준비되어 `1, 2, 3, 5, 4, 6`이 나옵니다. 그래도 모든 부모 우선 조건을 만족합니다.

**추가 설명.** 출력에서 각 해시의 위치를 기록한 뒤, 모든 부모 p와 자식 c에 대해 `position[p] < position[c]`인지 확인하면 됩니다. 2와 3 사이에는 선후 제약이 없습니다. 로그의 개수와 서로 다른 해시 수도 함께 확인해야 부모 조건만 만족한 채 일부 커밋이 누락되는 경우를 잡을 수 있습니다.

<details>
<summary>현재 코드 펼치기 · main.py 61–74행</summary>

```python
def topological_order(self) -> Iterator[Commit]:
    """Yield Commit records parent-first from this graph, with FIFO ties."""
    remaining = {
        commit_hash: len(commit.parents)
        for commit_hash, commit in self.commits.items()
    }
    ready = deque(commit_hash for commit_hash, count in remaining.items() if count == 0)
    while ready:
        commit_hash = ready.popleft()
        yield self.commits[commit_hash]
        for child in self.children[commit_hash]:
            remaining[child] -= 1
            if remaining[child] == 0:
                ready.append(child)
```

</details>

### 1-4. PATH가 최소 간선 경로와 No path를 출력하는가?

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

첫 세 줄은 두 간선짜리 최단 경로입니다. 마지막 세 결과는 차례대로 연결 단절, 자기 자신까지의 0간선 경로, 미등록 해시 오류입니다. No path와 Unknown commit을 구별해 보여 주세요.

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

[구현 코드 L91–124](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L91-L124) · [테스트 L155–184](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L155-L184)

**답변.** `path 00000001 00000004`에는 1→2→4, 1→3→4라는 2간선 경로가 있습니다. 1과 4 사이에 직접 연결이 없으므로 2가 최소입니다. 두 문자열이 처음 달라지는 자리에서 2가 앞서므로 결과는 `00000001 -> 00000002 -> 00000004`입니다.

**경계 사례.** 5까지 만든 뒤 1→5는 `No path`, 5→5는 해시 5 하나입니다. 존재하지 않는 해시를 넣으면 `Unknown commit` 오류가 나므로 유효한 두 정점이 끊긴 경우와 구별할 수 있습니다.

**추가 설명.** `path 00000002 00000003`도 확인합니다. 2→1→3과 2→4→3 모두 두 간선입니다. 첫 번째는 부모에서 자식으로 방향을 바꾸고, 두 번째는 자식에서 부모로 방향을 바꿉니다. 이 중 1이 4보다 앞서므로 전자가 선택됩니다. 형제 사이를 이동할 수 있다는 점과 동률 규칙을 한 번에 확인합니다.

<details>
<summary>현재 코드 펼치기 · main.py 103–112행</summary>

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

### 1-5. ANCESTORS는 모든 조상을 빠짐없이 출력하는가?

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

4의 조상 목록에는 부모 3과 2, 공통 루트 1이 한 번씩 나옵니다. 1은 존재하는 커밋이지만 부모가 없어 No ancestors가 나옵니다.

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

[구현 코드 L76–89](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L76-L89) · [테스트 L185–194](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L185-L194)

**답변.** `ancestors 00000004`의 결과는 3, 1, 2입니다. 직접 부모 3·2뿐 아니라 그 부모 1도 포함합니다. 스택에 넣을 때 방문 표시를 하므로 공통 조상 1은 한 번만 나옵니다. 시작점 4와 다른 연결 성분의 5는 조상에 포함되지 않습니다.

**확인 방법.** 출력 순서는 DFS 방문 순서이고 정답 집합은 {1, 2, 3}입니다. 루트 1에 같은 명령을 주면 `No ancestors`입니다.

**추가 설명.** 스택의 오른쪽을 꺼내는 방향으로 쓰면 `[4] → [2, 3] → [2, 1] → [2] → []`입니다. 2를 꺼냈을 때 부모 1은 이미 방문했습니다. 방문 집합이 없으면 병합이 반복되는 그래프에서 같은 조상으로 이어지는 경로마다 탐색을 되풀이하게 됩니다.

<details>
<summary>현재 코드 펼치기 · main.py 76–89행</summary>

```python
def ancestors(self, commit_hash: str) -> list[str]:
    """Return DFS-ordered ancestor hashes for commit_hash, or [] for a root."""
    self.get(commit_hash)
    stack = [commit_hash]
    visited = {commit_hash}
    order = []
    while stack:
        current = stack.pop()
        order.append(current)
        for parent in reversed(self.commits[current].parents):
            if parent not in visited:
                visited.add(parent)
                stack.append(parent)
    return order[1:]
```

</details>

### 1-6. 키워드·작성자 검색과 날짜·작성자 정렬이 동작하는가?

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

검색 네 건의 결과 수를 순서대로 세면 1, 1, 0, 2건입니다. 마지막 두 로그의 순서는 날짜 기준 1·2·3·4, 작성자 기준 3·4·1·2입니다. Ada Lee의 두 기록은 3이 4보다 먼저입니다.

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

검색 결과와 두 로그를 비교합니다. 작성자 정렬에서 Ada Lee의 3과 4가 이 순서를 유지합니다.

[구현 코드 L415–426](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L415-L427) · [테스트 L38–72](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L38-L72)

| 입력 | 병합 직후의 결과 | 확인 의미 |
| --- | --- | --- |
| `search "LOGIN FEATURE"` | 2 | 소문자 토큰과 연속 구문으로 일치 |
| `search --author="Ada Lee"` | 3, 4 | 공백이 있는 작성자명 전체가 일치 |
| `log --sort-by=date` | 예제 실행에서 1, 2, 3, 4 | UTC 생성 시각 오름차순, 동률이면 생성 순서 |
| `log --sort-by=author` | 3, 4, 1, 2 | Ada, Alice, Bora 순서이며 Ada의 두 커밋은 생성 순서 유지 |

**꼬리질문.** `login,`의 쉼표는 토큰에 남습니다. `search "feature login"`은 예제에서 순서가 달라 `No matches`입니다. 작성자명은 대소문자를 구분합니다.

**추가 설명.** `search "--author=Bob"`은 메시지에 등장한 토큰을 찾고 `search --author="Bob"`은 작성자명을 찾습니다. 따옴표를 해석한 결과가 같아도 원래 입력의 옵션 위치가 다릅니다. 날짜 정렬은 실제 생성 순서와 우연히 같을 수 있어, 시각을 5초·10초·1초·10초로 주입한 테스트로도 비교합니다. 기대 순서는 03, 01, 02, 04입니다.

<details>
<summary>현재 코드 펼치기 · main.py 415–427행</summary>

```python
case "SEARCH":
    query = args[0]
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
    print_commits((repo.graph.get(commit_hash) for commit_hash in hashes), "No matches")
```

</details>

<a id="part2"></a>

## 항목 2. 코드 구조와 책임

### 2-1. 커밋 저장소, 브랜치, HEAD, 사용자를 어떻게 분리했는가?

**현재 구현의 실행 결과**

```text
{'main': '00000004', 'feature': '00000002'}
main 00000004 Ada Lee
feature 00000002 Ada Lee Bora Park
```

첫 줄은 브랜치별 끝 해시입니다. 전환 후 세 번째 줄의 Ada Lee는 현재 사용자, Bora Park는 2를 만들었던 작성자입니다.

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

[구현 코드 L205–240](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L205-L240) · [테스트 L93–112](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L93-L112)

**답변.** `Commit`은 해시, 메시지, 작성자, 시각, 부모 튜플을 가진 불변 레코드입니다. `CommitGraph`가 이 레코드와 자식 인접 목록을 소유합니다. `Repository.branches`는 브랜치 이름을 끝 해시에 연결하고 `current_branch`는 선택한 이름을 저장합니다. `head` 속성은 그 이름으로 현재 끝을 읽습니다. `Repository.author`는 다음 커밋에 복사할 작성자명입니다.

**이 분리가 필요한 이유.** SWITCH 한 번은 선택된 이름만 바꿉니다. 기존 그래프와 작성자를 바꿀 필요가 없습니다. 같은 커밋을 여러 브랜치가 가리켜도 레코드는 하나입니다.

**추가 설명.** 같은 커밋을 두 브랜치에서 공유하는 동안에도 작성자는 그 커밋에 저장된 값입니다. 예를 들어 Ada가 feature로 전환하면 HEAD가 가리키는 2의 작성자는 Bora이고, 지금 새로 만드는 커밋의 작성자는 Ada입니다. 이전 기록과 현재 사용자 상태를 분리해야 이 차이를 보존할 수 있습니다.

<details>
<summary>현재 코드 펼치기 · main.py 208–214행</summary>

```python
def __init__(self) -> None:
    self.graph = CommitGraph()
    self.index = InvertedIndex()
    self.branches: dict[str, str | None] = {}
    self.current_branch = "main"
    self.author: str | None = None
    self.next_id = 1
```

</details>

### 2-2. 해시로 어떻게 빠르게 찾고 중복·충돌을 막는가?

**현재 구현의 실행 결과**

```text
Add login feature
ValueError Duplicate commit: 00000002
4 5
```

같은 레코드를 다시 넣으면 중복 예외가 발생합니다. 마지막 4와 5는 각각 저장된 커밋 수와 다음 발급 번호입니다.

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

[구현 코드 L42–59](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L42-L59) · [관련 구현 L242–251](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L242-L251)

**답변.** `graph.commits[commit_hash]`의 키는 해시 문자열, 값은 커밋 레코드이므로 평균 조회 비용은 O(1)입니다. ID 발급기는 1부터 증가하는 정수를 최소 8자리 16진수로 표현합니다. 같은 세션 안에서 카운터를 다시 쓰지 않으며 그래프 삽입 단계에서도 이미 존재하는 키를 검사합니다.

**한계.** 같은 메시지를 두 번 써도 ID가 다르고, 새 프로세스의 첫 커밋은 다시 00000001입니다. 세션 간 동일한 문자열을 같은 내용의 증거로 사용할 수 없습니다. 중복 ID로 직접 삽입하면 기존 값을 덮어쓰기 전에 ValueError가 발생합니다.

**추가 설명.** 해시 문자열이 같은 경우와 딕셔너리 내부 해시값이 우연히 같은 경우는 구분합니다. 전자는 같은 ID의 재등록으로 거부합니다. 후자는 딕셔너리가 실제 키의 동등성까지 검사해 구별합니다. `08x`의 8은 최소 표시 폭이어서 8자리를 넘겨도 상위 자릿수를 잘라내지 않습니다.

<details>
<summary>현재 코드 펼치기 · main.py 48–59행</summary>

```python
def add(self, commit: Commit) -> None:
    """Append a new node whose distinct parents already exist."""
    if commit.hash in self.commits:
        raise ValueError(f"Duplicate commit: {commit.hash}")
    if len(set(commit.parents)) != len(commit.parents):
        raise ValueError("Duplicate parents")
    for parent in commit.parents:
        self.get(parent)
    self.commits[commit.hash] = commit
    self.children[commit.hash] = []
    for parent in commit.parents:
        self.children[parent].append(commit.hash)
```

</details>

### 2-3. 커밋 추가 시 역색인을 언제, 어떻게 갱신하는가?

**현재 구현의 실행 결과**

```text
['00000002', '00000003']
['00000003', '00000004']
['00000004']
```

첫 줄의 add는 2·3에, 둘째 줄의 작성자 Ada Lee는 3·4에 연결됩니다. 마지막 줄에서 방금 만든 병합 기록도 검색됩니다.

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

[구현 코드 L134–165](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L134-L165) · [테스트 L125–138](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L125-L138)

**답변.** `Repository._record`가 레코드를 생성하고 그래프에 추가한 직후 `index.add(commit)`을 호출합니다. 이후 브랜치 끝과 다음 ID를 갱신합니다. 일반 커밋과 병합 커밋이 같은 기록 경로를 사용하므로 병합 직후에도 작성자와 메시지로 검색할 수 있습니다.

**예시.** 메시지 `Login login feature`는 소문자 토큰 login과 feature에 각각 같은 커밋 ID 하나를 등록합니다. 별도의 작성자 표에도 그 ID를 등록합니다. 이렇게 쓰기 시점에 비용을 지불하면 다음 조회에서 전체 메시지를 읽는 일을 줄입니다.

**추가 설명.** 정렬이나 출력 시점까지 색인을 미루면 막 생성한 커밋이 첫 검색에서 빠질 수 있습니다. 현재는 `graph.add → index.add → branches 갱신 → next_id 증가` 순서입니다. 후보 제한 테스트에서는 관련 없는 해시의 원문을 읽으려 하면 즉시 실패하도록 만들어 전체 순회 여부까지 확인합니다.

<details>
<summary>현재 코드 펼치기 · main.py 242–251행</summary>

```python
def _record(self, message: str, parents: tuple[str, ...]) -> Commit:
    assert self.author is not None
    commit = Commit(
        f"{self.next_id:08x}", message, self.author, datetime.now(timezone.utc), parents
    )
    self.graph.add(commit)
    self.index.add(commit)
    self.branches[self.current_branch] = commit.hash
    self.next_id += 1
    return commit
```

</details>

### 2-4. LOG, PATH, ANCESTORS의 탐색을 어떻게 재사용하는가?

**현재 구현의 실행 결과**

```text
['00000001', '00000002', '00000003', '00000004']
['00000002', '00000001', '00000003']
['00000003', '00000001', '00000002']
```

한 그래프를 세 번 읽어도 결과가 다릅니다. 전체 로그는 네 정점, 형제 사이 경로는 세 정점, 조상은 시작점 4를 뺀 세 정점입니다.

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

[구현 코드 L61–124](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L61-L124) · [테스트 L155–184](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L155-L184)

**답변.** 명령 파서는 입력과 출력을 맡고, `CommitGraph`는 `topological_order`, `shortest_path`, `ancestors`로 결과를 돌려줍니다. 같은 부모 튜플과 자식 목록을 읽되 LOG는 준비된 자식으로 진행하고 ANCESTORS는 부모만 따릅니다. PATH의 거리 계산과 경로 복원은 모두 `_neighbors`로 양방향 이웃을 얻습니다.

**테스트 근거.** 그래프 메서드에 테스트 그래프를 직접 주어 CLI 출력 형식에 의존하지 않고 경로를 비교할 수 있습니다. 별도 CLI 테스트는 사용자가 입력한 명령이 이 메서드까지 연결되는지 확인합니다.

**추가 설명.** `_neighbors`는 부모와 자식 목록을 chain으로 이어서 순회합니다. 이웃마다 새 합본 리스트를 만들 필요가 없습니다. LOG와 ANCESTORS에 같은 양방향 이웃 함수를 적용하면 각각 부모 수 계산과 조상 범위가 깨지므로, 공통 그래프 안에서도 간선 방향은 연산별로 선택합니다.

<details>
<summary>현재 코드 펼치기 · main.py 91–92행</summary>

```python
def _neighbors(self, commit_hash: str) -> Iterator[str]:
    return chain(self.commits[commit_hash].parents, self.children[commit_hash])
```

</details>

### 2-5. docstring과 주석은 어떤 기준으로 작성했는가?

**현재 구현의 실행 결과**

```text
None
['00000001']
[]
```

반환값 None, 원소 하나인 목록, 빈 목록이 CLI에서는 각각 No path, Path: 00000001, No ancestors로 표시됩니다.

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

[구현 코드 L94–114](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L94-L114) · [테스트 L45–72](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L45-L72)

**답변.** 호출자가 알아야 하는 반환 형태와 경계 조건을 docstring에 적었습니다. 예를 들어 `shortest_path(start, target)`은 연결된 경우 해시 목록, 끊긴 경우 None을 반환합니다. `ancestors`는 루트에 대해 빈 목록을 반환합니다. CLI는 그 값을 각각 `No path`, `No ancestors`로 표시합니다.

**코드 주석 예시.** 최단 경로에서 목적지부터 BFS를 시작하는 이유를 거리 계산 앞에 적었습니다. 다음 단계에서 거리가 1 작은 이웃만 남기려는 결정은 반복문만 읽어서는 목적을 파악하기 어렵기 때문입니다.

**추가 설명.** 주석을 검토할 때는 문서에 적은 동작을 테스트로 구별할 수 있는지 봅니다. 예컨대 연결이 끊기면 None, 같은 시작점과 목적지는 길이 1인 목록, 모르는 ID는 CommandError입니다. 호출부는 이 세 경우를 서로 다른 사용자 출력으로 변환합니다.

<details>
<summary>현재 코드 펼치기 · main.py 94–112행</summary>

```python
def shortest_path(self, start: str, target: str) -> list[str] | None:
    """Return the least lexical shortest path from start to target, or None if disconnected."""
    self.get(start)
    self.get(target)
    if start == target:
        return [start]

    # Distances measured from the destination tell us which next steps
    # can still complete a shortest path from the current node.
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

<a id="part3"></a>

## 항목 3. 알고리즘 선택의 근거

### 3-1. 커밋 그래프는 왜 DAG여야 하며 순환이 생기면 어떻게 되는가?

**현재 구현의 실행 결과**

```text
CommandError Unknown commit: X
False
```

자기 자신을 부모로 둔 X를 시도합니다. 부모 조회 시점에 X가 아직 등록되지 않아 예외가 나고, False로 삽입 전 상태가 유지됨을 확인합니다.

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

[구현 코드 L48–59](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L48-L59) · [테스트 L152–153](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L152-L153)

**답변.** 부모는 커밋을 만들 때 이미 존재하는 과거 상태입니다. 새 노드에서 부모로 갈 때마다 생성 순서가 줄고 부모 목록이 고정되므로 시작점으로 돌아올 수 없습니다. 자기 자신을 부모로 지정한 새 해시는 기존 부모 조회에 실패합니다.

**반례.** A의 부모가 B이고 B의 부모가 A라면 둘 중 누구도 먼저 출력할 수 없습니다. 손상된 그래프에 현재 Kahn 탐색을 적용하면 두 노드의 남은 부모 수가 0이 되지 않아 로그에서 빠집니다. 정상 삽입 경로가 이런 관계를 사전에 막습니다.

**추가 설명.** 병합 그래프 1–2–4–3–1을 따라 원을 그릴 수 있는 이유는 그 과정에서 간선 방향을 무시했기 때문입니다. 부모 쪽으로만 가면 4에서 2 또는 3으로, 다음에는 1로 가서 멈춥니다. DAG 판단에는 부모 방향을 쓰고 PATH의 거리 계산에만 양방향을 허용합니다.

<details>
<summary>현재 코드 펼치기 · main.py 48–59행</summary>

```python
def add(self, commit: Commit) -> None:
    """Append a new node whose distinct parents already exist."""
    if commit.hash in self.commits:
        raise ValueError(f"Duplicate commit: {commit.hash}")
    if len(set(commit.parents)) != len(commit.parents):
        raise ValueError("Duplicate parents")
    for parent in commit.parents:
        self.get(parent)
    self.commits[commit.hash] = commit
    self.children[commit.hash] = []
    for parent in commit.parents:
        self.children[parent].append(commit.hash)
```

</details>

### 3-2. LOG의 부모 우선 순서를 어떻게 보장하는가?

**현재 구현의 실행 결과**

```text
00000001 ()
00000002 ('00000001',)
00000003 ('00000001',)
00000005 ('00000002',)
00000004 ('00000003', '00000002')
00000006 ('00000004', '00000005')
```

각 줄 왼쪽은 출력된 해시, 오른쪽은 모든 부모입니다. 4의 부모 3·2와 6의 부모 4·5가 각각 자식보다 앞선 줄에 있는지 확인합니다.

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

[구현 코드 L61–74](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L61-L74) · [테스트 L155–175](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L155-L175)

**답변.** Kahn 위상 정렬을 사용합니다. 각 정점의 미출력 부모 수를 세고 0인 정점을 FIFO 큐에 넣습니다. 하나를 출력할 때 자식들의 수를 1씩 줄여 새로 0이 된 자식만 큐에 추가합니다. 큐에 들어간 모든 정점의 부모는 이미 출력됐다는 조건이 계속 성립합니다.

**손으로 검산.** 4의 초기 수는 2입니다. 2를 출력하면 1, 3을 출력하면 0이 되어 그때 4를 예약합니다. 모든 정점과 간선을 한 번씩 처리하므로 시간 O(V+E), 추가 공간 O(V)입니다.

**추가 설명.** 큐의 변화를 쓰면 `[1] → [2, 3] → [3] → [4] → []`입니다. 여러 루트가 있으면 처음부터 모두 큐에 들어갑니다. 남은 부모 수는 호출마다 새 딕셔너리에 계산하므로 LOG를 두 번 호출해도 원래 부모 목록과 다음 탐색 결과를 보존합니다.

<details>
<summary>현재 코드 펼치기 · main.py 61–74행</summary>

```python
def topological_order(self) -> Iterator[Commit]:
    """Yield Commit records parent-first from this graph, with FIFO ties."""
    remaining = {
        commit_hash: len(commit.parents)
        for commit_hash, commit in self.commits.items()
    }
    ready = deque(commit_hash for commit_hash, count in remaining.items() if count == 0)
    while ready:
        commit_hash = ready.popleft()
        yield self.commits[commit_hash]
        for child in self.children[commit_hash]:
            remaining[child] -= 1
            if remaining[child] == 0:
                ready.append(child)
```

</details>

### 3-3. PATH에서 BFS를 쓰고 연결을 무방향으로 보는 이유는?

**현재 구현의 실행 결과**

```text
['00000003', '00000002']
['00000001', '00000002', '00000004']
['00000002', '00000001', '00000003']
```

4의 이웃 목록에는 3이 먼저 나오지만 1→4 경로는 2를 거칩니다. 발견 순서와 사전순 동률 처리가 독립적이라는 증거입니다.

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

[구현 코드 L94–124](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L94-L124) · [테스트 L155–184](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L155-L184)

**답변.** 명세의 거리는 부모 연결을 몇 번 거치는지이며 모든 간선 비용이 1입니다. 부모와 자식을 모두 이웃으로 보면 형제 커밋도 공통 부모를 거쳐 이동할 수 있습니다. BFS는 거리별로 정점을 방문하므로 최초 방문 거리가 최단 거리입니다.

**동률 처리.** 목적지에서 거리를 구한 뒤 출발점부터 거리를 1 줄이는 이웃만 고릅니다. 이 중 해시 조각이 가장 작은 쪽을 택하면 처음 달라지는 자리에서 전체 경로 문자열도 가장 작습니다. 연결 성분 크기에 대해 시간 O(V+E), 추가 공간 O(V)입니다.

**추가 설명.** 목적지 4로부터 계산한 거리 표는 `{4: 0, 3: 1, 2: 1, 1: 2}`입니다. 3이 먼저 발견되어도 1에서 복원할 때 거리 1인 이웃 전체를 다시 비교하므로 2를 고릅니다. 매번 거리가 정확히 1씩 줄어드는 것이 최단성의 근거이고, 첫 차이에서 작은 조각을 택하는 것이 사전순의 근거입니다.

<details>
<summary>현재 코드 펼치기 · main.py 114–124행</summary>

```python
path = [start]
current = start
while current != target:
    next_distance = distance[current] - 1
    current = min(
        (neighbor for neighbor in self._neighbors(current)
         if distance[neighbor] == next_distance),
        key=lambda neighbor: neighbor + "->",
    )
    path.append(current)
return path
```

</details>

### 3-4. 직접 구현한 정렬의 평균·최악 복잡도와 안정성은?

**현재 구현의 실행 결과**

```text
merge_sort [('A', 2), ('A', 3), ('B', 1)]
insertion_sort [('A', 2), ('A', 3), ('B', 1)]
original [('B', 1), ('A', 2), ('A', 3)]
```

두 결과에서 A의 번호가 모두 2, 3입니다. 마지막 줄은 두 정렬이 입력 목록을 보존했음을 보여 줍니다.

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

[구현 코드 L168–203](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L168-L203) · [테스트 L195–203](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L195-L203)

**병합 정렬.** 폭 1, 2, 4 순서로 정렬된 두 구간을 합칩니다. 단계마다 n개를 처리하고 단계 수가 약 log₂n이므로 평균·최악 O(n log n), 추가 공간 O(n)입니다. 동률이면 왼쪽 구간에서 먼저 가져와 입력 순서를 보존합니다.

**삽입 정렬.** 이미 정렬된 앞부분에서 현재 키보다 큰 값만 한 칸씩 밀어 넣습니다. 역순 입력은 이동 횟수가 1+2+…+(n−1)이므로 최악 O(n²), 일반적인 무작위 입력에서도 평균 O(n²)입니다. 이미 정렬된 입력은 O(n)입니다. 동률 원소를 밀지 않아 안정적이며 결과 복사본은 O(n)입니다.

**추가 설명.** 동률 원소를 `[(B, 1), (A, 2), (A, 3)]`처럼 구별해 보면 이름으로 정렬한 결과는 `[(A, 2), (A, 3), (B, 1)]`입니다. 병합에서 동률일 때 오른쪽을 먼저 선택하거나 삽입에서 같은 값까지 밀면 두 A의 순서가 뒤집힐 수 있습니다. 테스트는 원본 목록의 순서도 다시 확인합니다.

<details>
<summary>현재 코드 펼치기 · main.py 168–188행</summary>

```python
def merge_sort(items: Iterable[T], *, key: Callable[[T], Any]) -> list[T]:
    """Return items stably ordered by key, e.g. merge_sort([3, 1], key=int) gives [1, 3]."""
    source = list(items)
    destination = source.copy()
    length = len(source)
    width = 1
    while width < length:
        for start in range(0, length, 2 * width):
            middle = min(start + width, length)
            end = min(start + 2 * width, length)
            left, right = start, middle
            for position in range(start, end):
                if left < middle and (right == end or key(source[left]) <= key(source[right])):
                    destination[position] = source[left]
                    left += 1
                else:
                    destination[position] = source[right]
                    right += 1
        source, destination = destination, source
        width *= 2
    return source
```

</details>

### 3-5. 역색인은 순회 검색보다 왜 빠른가?

**현재 구현의 실행 결과**

```text
add ['00000002', '00000003']
login ['00000002']
feature ['00000002', '00000003']
['00000002']
```

feature는 두 건이고 login은 한 건이므로 마지막 구문 검색에서 원문을 확인할 후보는 2 한 건입니다. 병합 메시지의 'feature'에는 작은따옴표가 남아 별도 토큰입니다.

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

[구현 코드 L127–165](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L127-L165) · [테스트 L125–138](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L125-L138)

**답변.** 순회 검색은 질의마다 전체 메시지의 문자를 읽어 일치 여부를 검사합니다. 역색인은 토큰 또는 작성자명에서 해시 목록으로 바로 이동합니다. 키 길이와 레코드당 출력량을 상수로 보면 단일 토큰의 평균 비용은 O(1+k)이며 k는 결과 수입니다.

**한계도 설명하기.** 만 건 중 세 건만 일치하면 세 건의 해시를 읽습니다. 반대로 만 건에 모두 있는 토큰은 결과 출력만 만 건입니다. 여러 단어 질의는 가장 짧은 목록부터 교집합을 구하고 후보 원문에서 순서와 연속성을 검사하므로 단일 토큰보다 비용이 큽니다.

**추가 설명.** 구문 검색에서 add의 목록이 1만 건, login의 목록이 3건이면 세 건부터 검사합니다. 공통 해시에 대해서만 메시지를 다시 토큰화합니다. 한 후보의 토큰 수가 m이고 구문 길이가 q이면 현재 슬라이스 비교는 최악 O(mq)입니다. 구문 검색이 많아지면 토큰별 등장 위치를 함께 저장해 연속 위치를 대조할 수 있으며, 그만큼 색인 공간이 늘어납니다.

<details>
<summary>현재 코드 펼치기 · main.py 147–165행</summary>

```python
postings = []
for word in dict.fromkeys(phrase):
    matches = self.keywords.get(word)
    if matches is None:
        return
    postings.append(matches)
if len(phrase) == 1:
    yield from postings[0]
    return

smallest = min(postings, key=len)
phrase_length = len(phrase)
for commit_hash in smallest:
    if not all(commit_hash in matches for matches in postings):
        continue
    words = graph.get(commit_hash).message.lower().split()
    if any(words[i:i + phrase_length] == phrase
           for i in range(len(words) - phrase_length + 1)):
        yield commit_hash
```

</details>

<a id="part4"></a>

## 항목 4. 요구사항이 달라질 때의 설계

### 4-1. 커밋 수가 10배 늘면 어디가 병목이고 어떻게 개선하는가?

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

[현재 구현 L101–124](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L101-L124) · [테스트 L185–194](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L185-L194)

**답변.** 부모 수와 평균 메시지 길이가 비슷하면 그래프와 역색인의 항목 수도 대략 10배가 됩니다. 전체 LOG는 출력만으로도 전체 커밋 수에 비례합니다. 한 성분 전체를 훑는 PATH에서는 거리 표와 큐가 커집니다. 날짜·작성자 로그를 반복하면 매번 전체 병합 정렬을 수행합니다. 어느 비용이 지배적인지는 조회 종류, 연결 성분 크기와 결과 건수에 달려 있습니다.

**개선 순서.** 같은 목적지에 PATH가 반복되면 거리 표를 재사용하되 병합으로 지름길이 생길 때 무효화해야 합니다. 한 번뿐인 장거리 질의에는 양방향 BFS를 고려하고 동률 후보까지 보존하는지 별도 검증합니다. 읽기가 많은 작성자 로그는 정렬 결과를 캐시하고 커밋 생성 때 만료시킬 수 있습니다. 개선 전후에는 같은 그래프와 질의에서 방문 정점 수, 최대 큐 길이, 응답 시간을 함께 비교합니다.

**추가 설명.** 커밋이 1만 개에서 10만 개로 늘 때 n log₂n의 비율은 약 12.5배, n²은 100배입니다. 이는 입력 분포가 비슷하다는 가정의 연산량 추정입니다. 예를 들어 루트에 자식이 집중된 그래프는 BFS 큐가 넓어지고, 긴 단일 이력은 큐가 좁아도 거리 표는 전체 길이에 비례합니다. 두 형태를 따로 측정해야 메모리 병목을 구별할 수 있습니다.

<details>
<summary>현재 코드 펼치기 · main.py 103–112행</summary>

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

### 4-2. PATH를 부모 방향으로만 허용하면 결과와 구현은 어떻게 달라지는가?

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

[현재 구현 L91–124](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L91-L124) · [테스트 L155–184](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L155-L184)

**결과.** 출발점 자신과 그 조상만 도착 가능합니다. 공통 예제에서 1→4와 형제 사이 2→3은 `No path`가 됩니다. 4→1은 두 부모 중 사전순이 앞선 2를 거쳐 4→2→1이고, 4→4는 그대로 4 하나입니다.

**구현.** 현재 알고리즘은 목적지부터 거리를 계산합니다. 이를 유지하려면 역방향 BFS 단계에서는 **자식 목록**을 따라가 목적지에 도달할 수 있는 후손의 거리를 채웁니다. 출발점에서 복원할 때는 **부모 목록** 중 거리가 1 작은 최소 해시를 고릅니다. 두 단계의 이웃을 모두 부모로 바꾸면 목적지가 루트인 경우 첫 BFS가 즉시 끝나 후손의 거리를 잃습니다.

**추가 설명.** 검증할 때는 방향을 뒤집은 쌍을 함께 씁니다. 부모 전용 규칙에서 목적지가 1이면 역방향 BFS가 자식 2와 3, 이어서 4를 발견합니다. 반대로 목적지가 4이면 이 예제에서 4의 자식이 없어 1의 거리가 기록되지 않습니다. 기존 무방향 경로 테스트의 기준 그래프도 자식에서 부모로만 이동하도록 바꿔야 합니다.

<details>
<summary>현재 코드 펼치기 · main.py 91–112행</summary>

```python
def _neighbors(self, commit_hash: str) -> Iterator[str]:
    return chain(self.commits[commit_hash].parents, self.children[commit_hash])

def shortest_path(self, start: str, target: str) -> list[str] | None:
    """Return the least lexical shortest path from start to target, or None if disconnected."""
    self.get(start)
    self.get(target)
    if start == target:
        return [start]

    # Distances measured from the destination tell us which next steps
    # can still complete a shortest path from the current node.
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

### 4-3. 작성자 정렬에도 부모 우선 조건을 추가하면 어떻게 해결하는가?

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

[현재 구현 L61–74](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L61-L74) · [관련 구현 L267–272](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L267-L272)

**답변.** 위상 정렬의 준비 큐에서 다음 정점을 고르는 규칙을 바꿉니다. 남은 부모 수가 0인 커밋만 후보에 넣고 그중 작성자명이 가장 앞선 커밋을 꺼냅니다. 작성자가 같을 때 생성 순서를 보존하려면 비교 키를 (작성자명, 생성 순번)으로 둡니다. 수행 효율을 위해 이 키를 비교하는 최소 힙을 직접 구현할 수 있습니다.

**예제로 비교.** 현재 전역 작성자순은 3, 4, 1, 2입니다. 강화된 조건에서는 루트 1을 먼저 출력합니다. 이제 2(Bora)와 3(Ada)가 준비되어 3을 고릅니다. 4는 2의 출력을 기다려야 하므로 최종 순서는 **1, 3, 2, 4**입니다. 부모가 Z이고 자식이 A인 경우에도 부모 우선이므로 작성자 우선순위의 적용 범위는 준비된 정점 사이입니다. 힙 삽입·삭제는 정점마다 한 번이고 간선은 한 번씩 처리해 O(E+V log V)입니다.

**추가 설명.** 준비 집합의 변화는 `{1} → {2, 3} → {2} → {4}`입니다. 단순히 위상 정렬 결과를 작성자명으로 다시 안정 정렬하면 서로 다른 키의 순서는 바뀔 수 있습니다. 예제의 3이 부모 1보다 앞서게 됩니다. 따라서 준비 집합에서 꺼내는 시점에만 작성자 우선순위를 적용해야 합니다.

<details>
<summary>현재 코드 펼치기 · main.py 267–272행</summary>

```python
def log(self, order: str | None = None) -> Iterable[Commit]:
    if order is None:
        return self.graph.topological_order()
    if order == "date":
        return merge_sort(self.graph.commits.values(), key=lambda commit: commit.timestamp)
    return merge_sort(self.graph.commits.values(), key=lambda commit: commit.author)
```

</details>

### 4-4. 카운터와 난수 ID를 교체하면 테스트·재현성·디버깅은 어떻게 변하는가?

**현재 구현의 실행 결과**

```text
A 00000001 00000002
B 00000001 00000002
```

두 저장소 모두 1, 2가 나옵니다. **난수 방식의 예상 결과** — 실행마다 ID와 사전순 경로 선택이 달라질 수 있습니다. 같은 세션의 두 ID가 다르고 두 번째의 부모가 첫 번째 ID인지 검증하는 방식으로 바꿉니다.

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

[현재 구현 L242–251](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L242-L251) · [관련 구현 L48–59](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L48-L59)

**답변.** 카운터는 새 세션에서 같은 순서로 커밋하면 같은 해시가 나오므로 README의 명령을 복사할 수 있고 문제 경로도 재현하기 쉽습니다. 난수는 실행마다 값이 달라질 수 있고 이미 발급한 값과 충돌할 수 있습니다. 등록 전 기존 키를 확인하고 충돌하면 새 후보를 뽑아야 합니다.

**테스트 설계.** 생성기를 주입해 테스트에서는 고정 시드 또는 정해 둔 후보열을 사용합니다. 예를 들어 후보 A, A, B를 주면 두 번째 커밋은 A 충돌 뒤 B로 등록돼야 합니다. 기능 테스트는 반환된 ID로 부모·경로를 검증하고, 동률 경로는 실제 발급된 해시로 기대 문자열을 계산합니다. 난수 ID를 카운터로 되돌릴 때는 기존 ID와 충돌하지 않도록 다음 카운터를 정해야 합니다. 운영 디버깅에서는 실제 발급 ID와 부모 관계를 함께 기록해야 같은 이력을 복원할 수 있습니다.

**추가 설명.** 난수 후보가 계속 충돌하면 재시도 횟수에 상한을 두고 명시적인 실패를 반환하도록 설계할 수 있습니다. 실패 시 그래프 크기, 브랜치 끝, 색인이 호출 전과 같은지 확인합니다. 사전순 동률 테스트에는 생성 순서가 B, A인 두 후보를 넣어 ID 비교가 생성 순서에 우연히 의존하는지도 검증합니다.

<details>
<summary>현재 코드 펼치기 · main.py 242–251행</summary>

```python
def _record(self, message: str, parents: tuple[str, ...]) -> Commit:
    assert self.author is not None
    commit = Commit(
        f"{self.next_id:08x}", message, self.author, datetime.now(timezone.utc), parents
    )
    self.graph.add(commit)
    self.index.add(commit)
    self.branches[self.current_branch] = commit.hash
    self.next_id += 1
    return commit
```

</details>

<a id="part5"></a>

## 항목 5. 보너스 크레딧 확인

| 보너스 | 시연 | 평가자가 볼 근거 |
| --- | --- | --- |
| Diff | 첫 파일에 keep와 old, 둘째 파일에 keep와 new를 한 줄씩 쓰고 `diff "before file.txt" "after file.txt"` 실행 | 공통 keep 앞에 두 칸, 삭제 old 앞에 `- `, 추가 new 앞에 `+ `가 붙습니다. LCS 표를 따라가며 두 입력의 줄 순서를 지킵니다. |
| Merge | 공통 예제에서 main의 끝이 3이고 feature의 끝이 2일 때 `merge feature` 실행 | 부모 튜플은 (3, 2), 새 main 끝은 4, feature 끝은 2입니다. 브랜치 포인터와 부모 순서는 자동 테스트에서도 검사합니다. |
| 정렬 성능 비교 | `benchmark 250 1000 2500` 실행 | 각 크기에서 같은 난수 목록을 두 직접 구현 정렬에 주고 5회 중앙값을 ms로 출력합니다. 무작위 입력에서 크기 증가에 따른 두 알고리즘의 증가 폭을 비교합니다. |

실제 수치와 실행 기록은 [보너스 검증](../README.md#보너스-검증)에서 확인할 수 있습니다. 저장소 루트에서 `python -B -m unittest discover -s tests -v`를 실행하면 기본 동작과 경계 사례를 함께 재검증할 수 있습니다.
### 보너스 구현을 코드로 설명하기

**Diff** · [구현 코드 L275–309](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L275-L309) · [테스트 L204–240](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L204-L240)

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

대괄호 아래 두 묶음은 입력 파일입니다. diff 명령 아래에서 공백 두 칸으로 시작하는 keep는 공통, - old는 첫 파일에서 삭제, + new는 둘째 파일에 추가된 줄입니다.

임시 폴더에 파일 두 개를 만들고 원문과 실제 비교 결과를 표시합니다. 시연이 끝나면 임시 폴더를 정리합니다.

표의 각 칸에는 두 위치에서 시작하는 공통 부분 수열의 최대 길이를 저장합니다. 줄이 다르면 한쪽을 건너뛴 두 칸을 비교하고 동률이면 삭제를 먼저 출력합니다. 공통 길이가 L이면 삭제 m−L개와 추가 n−L개가 필요합니다. 테스트는 결과에서 추가 줄을 빼면 첫 입력이, 삭제 줄을 빼면 둘째 입력이 복원되는지도 확인합니다.

**Merge** · [구현 코드 L257–265](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L257-L265) · [테스트 L93–112](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L93-L112)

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

4를 만든 뒤 feature로 돌아가 5를 새로 만들었습니다. 5의 조상이 2, 1뿐이므로 병합 당시 feature의 끝은 2였음을 확인할 수 있습니다. 이 시연의 5는 1-4에서 만든 독립 루트와 다른 세션의 커밋입니다.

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

병합 후 feature에서 새 커밋 5를 만듭니다. 조상은 2와 1입니다. 이 시연에서는 5가 feature의 후속 커밋입니다.

부모 순서는 현재 끝, 대상 끝입니다. 두 끝이 같거나 하나라도 비어 있으면 기록 전에 오류를 반환합니다. 서로 다른 두 끝이면 한쪽이 다른 쪽의 조상이어도 병합 커밋을 만듭니다. 테스트는 부모 튜플과 양쪽 브랜치 포인터를 직접 확인합니다.

**Benchmark** · [구현 코드 L311–333](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/main.py#L311-L333) · [테스트 L223–240](https://github.com/hollith7-web/mini-git/blob/94841411270e87bdf3b3bb9ee4ab045b2aafb4e9/tests/test_mini_git.py#L223-L240)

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

각 열은 5회 측정의 중앙값(ms)입니다. 이 실행에서 입력이 250개에서 2,500개로 10배 늘 때 병합 정렬은 약 12.4배, 삽입 정렬은 약 102.7배 걸렸습니다. 재실행할 때는 수치 자체보다 같은 입력에서 두 열의 증가 폭을 비교하세요.

시간은 실행할 때마다 달라집니다. 크기별로 두 정렬의 중앙값을 비교하세요.

입력 생성과 결과 비교는 측정 구간 밖에서 수행합니다. 두 정렬 함수의 원본 복사 시간은 포함됩니다. 측정값 다섯 개를 직접 구현한 삽입 정렬로 정렬해 가운데 값을 사용합니다. 실행 시간이 매번 달라지므로 테스트에서는 특정 밀리초 값 대신 요청한 크기와 결과 형식을 검사합니다.

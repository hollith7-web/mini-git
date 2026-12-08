# Mini Git

커밋 메시지, 작성자, 생성 시각, 부모 관계를 메모리에 기록하고 브랜치와 이력을 탐색하는 CLI입니다. 한 세션에서 저장소를 만들고 분기와 병합을 재현할 수 있습니다. `DIFF`는 지정한 텍스트 파일 두 개를 비교합니다.

## 실행

Python 3.10 이상에서 `main.py`가 있는 폴더를 열고 실행합니다. 추가 패키지는 필요 없습니다.

```text
python main.py
```

`mini-git>` 뒤에 명령을 한 줄씩 입력합니다. 명령어의 대소문자는 자유입니다. 공백이 있는 인자는 큰따옴표 또는 작은따옴표로 감쌉니다. 명령의 옵션 이름과 값, 브랜치명, 작성자명, 해시는 입력된 대소문자를 사용합니다. 작성자명과 브랜치명에 큰따옴표를 넣으려면 작은따옴표로 감쌀 수 있습니다. Windows 경로의 역슬래시는 그대로 입력합니다. `EXIT`, `QUIT`, EOF 또는 Ctrl+C로 종료하면 세션 데이터가 사라집니다.

## 명령

| 입력 | 동작 |
| --- | --- |
| `INIT <user_name>` | 첫 실행에서 `main`과 HEAD를 설정합니다. 두 번째 호출부터 이후 커밋의 작성자를 바꿉니다. |
| `BRANCH <branch_name>` | 현재 HEAD를 가리키는 브랜치를 생성합니다. 브랜치 전환은 `SWITCH`로 합니다. |
| `SWITCH <branch_name>` | HEAD를 지정한 브랜치로 전환합니다. |
| `COMMIT <message>` | 현재 브랜치의 끝에 커밋을 추가하고 해시를 출력합니다. 끝 커밋이 없는 브랜치에서는 루트가 생깁니다. |
| `LOG` | 저장소 전체의 커밋을 부모 우선 위상 순서로 출력합니다. |
| `LOG --sort-by=date` | 전체 커밋을 UTC 타임스탬프 오름차순으로 출력합니다. |
| `LOG --sort-by=author` | 전체 커밋을 작성자명 오름차순(Python 문자열 비교)으로 출력합니다. |
| `PATH <commit1> <commit2>` | 부모와 자식 양방향으로 탐색해 간선 수가 가장 적은 경로를 출력합니다. 동률이면 `hash1->hash2->...`의 사전순 최솟값을 고릅니다. |
| `ANCESTORS <commit_hash>` | 시작 커밋에서 부모 방향으로 도달할 수 있는 모든 커밋의 해시를 한 번씩 출력합니다. |
| `SEARCH <keyword>` | 메시지의 공백 단위 토큰을 소문자로 바꿔 일치하는 커밋을 찾습니다. 여러 단어는 원래 순서대로 연속해 있어야 합니다. |
| `SEARCH --author=<name>` | 작성자명이 정확히 일치하는 커밋을 찾습니다. 예를 들어 `SEARCH --author="Alice Kim"`입니다. |
| `MERGE <branch_name>` | 현재 브랜치와 대상 브랜치의 두 끝 커밋을 이 순서대로 부모로 둔 커밋을 추가합니다. |
| `DIFF <file1> <file2>` | UTF-8 텍스트 두 개를 줄 단위로 비교합니다. 두 칸으로 시작하는 줄은 공통, `- `는 삭제, `+ `는 추가입니다. |
| `BENCHMARK [n ...]` | 양의 정수 크기별로 병합 정렬과 삽입 정렬의 실행 시간을 비교합니다. 기본 크기는 250, 1000, 2500입니다. |

- 커밋 ID는 1부터 증가하는 값을 최소 8자리 16진수로 표시합니다. 예제의 ID는 새 프로세스에서 재현됩니다. 함수 `Repository.init`은 재호출 시 기존 이력, 현재 브랜치, ID 카운터를 유지합니다.
- 작성자 검색과 키워드 검색은 생성 순서로 출력합니다. `login` 검색은 `Login`과 일치하고, 구두점이 토큰에 남으므로 `login,`은 별도로 검색합니다. 옵션 형태의 일반 토큰은 `SEARCH "--quiet"`처럼 검색할 수 있습니다.
- 옵션을 준 `LOG`는 선택한 비교 기준이 출력 순서를 결정합니다. 정렬 키가 같으면 커밋 생성 순서를 유지합니다.
- 두 끝이 같거나 어느 쪽이든 끝 커밋이 비어 있으면 `MERGE`는 오류를 출력합니다. 두 끝이 서로 다르면 한쪽이 조상인 경우에도 새 병합 커밋을 만듭니다. 병합 후에는 현재 브랜치의 포인터만 새 커밋을 가리킵니다.
- `DIFF`와 `BENCHMARK`는 저장소 초기화 없이 실행할 수 있습니다. Diff는 UTF-8 BOM을 허용하고 CRLF와 LF, 마지막 줄바꿈 유무를 같은 줄 내용으로 취급합니다.

## 재현 예제

새 세션에서 다음 명령을 차례로 입력합니다.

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
log
path 00000001 00000004
ancestors 00000004
search "LOGIN FEATURE"
search --author="Ada Lee"
log --sort-by=date
log --sort-by=author
switch island
commit "Independent root"
path 00000001 00000005
quit
```

| 확인할 명령 | 예상 결과 |
| --- | --- |
| `LOG` | `00000001`, `00000002`, `00000003`, `00000004` 순서. 각 항목에 해시, 작성자, 시각, 메시지가 표시됩니다. |
| 첫 번째 `PATH` | `Path: 00000001 -> 00000002 -> 00000004` |
| `ANCESTORS` | `Ancestors: 00000003, 00000001, 00000002` |
| 키워드 검색 | `00000002` 한 건 |
| 작성자 검색 | `00000003`, `00000004` 두 건 |
| 날짜 정렬 | 정상적으로 시간이 진행하는 세션에서 `00000001`부터 `00000004`까지 생성 순서 |
| 작성자 정렬 | `00000003`, `00000004`, `00000001`, `00000002` 순서 |
| 마지막 `PATH` | `No path` |

준비된 세션에서 `LOG --sort-by=message`나 `COMMIT "닫히지 않은 메시지`를 입력하면 `Invalid args`, `SWITCH missing`은 `Unknown branch: missing`, `ANCESTORS deadbeef`는 `Unknown commit: deadbeef`를 출력합니다. 초기화 전 저장소 명령에는 `Repository not initialized`가 표시됩니다. 연결되지 않은 두 커밋은 `No path`, 두 인자로 동일한 커밋을 주면 그 해시 하나가 표시됩니다.

### Diff 재현

현재 폴더에 UTF-8로 `before file.txt`와 `after file.txt`를 만들고, 전자에는 `keep`, `old`를 한 줄씩 입력합니다. 후자에는 `keep`, `new`를 한 줄씩 입력합니다.

```text
mini-git> diff "before file.txt" "after file.txt"
  keep
- old
+ new
```

### 정렬 성능 비교

`BENCHMARK 250 1000 2500`은 각 크기에서 고정 시드로 생성한 동일한 난수 목록을 두 알고리즘에 각각 주고, 5회 시간의 중앙값을 밀리초로 출력합니다. 각 호출은 원본을 복사해 정렬하며 복사 시간도 포함합니다. 아래는 Windows에서 Python 3.12.10으로 실행한 예입니다. 측정값은 시스템과 실행 시점에 따라 달라집니다.

| 입력 크기 | 병합 정렬 (ms) | 삽입 정렬 (ms) |
| ---: | ---: | ---: |
| 250 | 0.842 | 2.958 |
| 1,000 | 3.082 | 48.290 |
| 2,500 | 6.422 | 217.046 |

병합 정렬은 평균과 최악 모두 `O(n log n)`입니다. 삽입 정렬은 평균·최악 `O(n²)`, 이미 정렬된 경우 `O(n)`입니다. 두 구현 모두 동률인 원소의 입력 순서를 보존합니다.

## 코드와 동료평가 자료

`main.py`의 `CommitGraph`가 위상 순서, 최단 경로, 조상을 계산합니다. `InvertedIndex`는 메시지 토큰과 작성자를 색인합니다. 정렬과 줄 비교는 각각 독립 함수에 있고 `execute`가 명령을 연결합니다. 복잡도, 동작 근거, 시연 흐름과 예상 질문은 [동료평가 가이드](docs/peer-review.md)에 정리했습니다.

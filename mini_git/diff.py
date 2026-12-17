"""DIFF 명령에서 두 텍스트 파일의 줄을 비교한다."""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path

from .models import CommandError


def diff_lines(before: list[str], after: list[str]) -> Iterator[tuple[str, str]]:
    """두 파일에서 순서를 유지하며 공통으로 남길 수 있는 줄을 최대한 많이 찾는다."""
    m, n = len(before), len(after)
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

    # 표를 앞에서부터 따라간다. 두 선택의 길이가 같으면 삭제를 먼저 표시한다.
    i = 0
    j = 0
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
    # 한쪽 파일이 먼저 끝나면 남은 줄은 모두 삭제 또는 추가다.
    for line in before[i:]:
        yield "-", line
    for line in after[j:]:
        yield "+", line


def read_lines(filename: str) -> list[str]:
    """UTF-8 파일을 줄 단위로 읽고 맨 앞의 BOM과 각 줄의 줄바꿈을 제거한다."""
    try:
        with Path(filename).open(encoding="utf-8-sig") as file:
            return [line.removesuffix("\n") for line in file]
    except (OSError, UnicodeError) as error:
        raise CommandError(f"Cannot read file: {filename} ({error})") from None

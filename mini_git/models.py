"""저장소와 명령 처리기가 함께 사용하는 커밋 기록과 오류 타입."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


class CommandError(ValueError):
    """한 줄의 명령이 실패하면 이유를 출력하고 다음 입력을 받는다."""


@dataclass(frozen=True)
class Commit:
    """커밋 하나의 기록. frozen=True로 생성 후 필드 재할당을 막는다."""

    hash: str
    message: str
    author: str
    timestamp: datetime
    # 부모 해시를 생성 당시 순서로 보관한다. 루트는 (), 병합은 (현재, 상대)다.
    parents: tuple[str, ...]

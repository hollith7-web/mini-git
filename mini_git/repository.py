"""저장소 한 개의 작성자, 브랜치, 그래프와 역색인을 관리한다."""

from __future__ import annotations

from collections.abc import Iterable
from datetime import datetime, timezone

from .graph import CommitGraph
from .index import InvertedIndex
from .models import CommandError, Commit
from .sorting import merge_sort


class Repository:
    """현재 브랜치와 작성자를 관리하고 커밋을 그래프와 색인에 함께 반영한다."""

    def __init__(self) -> None:
        self.graph = CommitGraph()
        self.index = InvertedIndex()
        # branches는 이름 → 마지막 커밋 해시, current_branch는 현재 선택한 이름이다.
        self.branches: dict[str, str | None] = {}
        self.current_branch = "main"
        self.author: str | None = None
        self.next_id = 1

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

    def _branch_tip(self, name: str) -> str | None:
        if name not in self.branches:
            raise CommandError(f"Unknown branch: {name}")
        return self.branches[name]

    def branch(self, name: str) -> None:
        """현재 끝의 해시만 복사한다. 새 브랜치로 이동하려면 SWITCH를 쓴다."""
        if name in self.branches:
            raise CommandError(f"Branch already exists: {name}")
        self.branches[name] = self.head

    def switch(self, name: str) -> None:
        self._branch_tip(name)
        self.current_branch = name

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

    def commit(self, message: str) -> Commit:
        head = self.head
        if head is None:
            return self._record(message, ())
        # 원소가 하나인 튜플에는 쉼표가 필요하다.
        return self._record(message, (head,))

    def merge(self, name: str) -> Commit:
        """서로 다른 두 끝을 현재 브랜치, 상대 브랜치 순서로 부모에 기록한다."""
        target = self._branch_tip(name)
        head = self.head
        if head is None or target is None:
            raise CommandError("Cannot merge without two commits")
        if head == target:
            raise CommandError("Cannot merge identical tips")
        return self._record(f"Merge branch '{name}'", (head, target))

    def log(self, order: str | None = None) -> Iterable[Commit]:
        if order is None:
            return self.graph.topological_order()
        # 옵션이 있는 두 경우 모두 병합 정렬을 사용하고 비교 기준만 바꾼다.
        commits = self.graph.commits.values()
        if order == "date":
            return merge_sort(commits, key=lambda commit: commit.timestamp)
        return merge_sort(commits, key=lambda commit: commit.author)

"""커밋과 부모·자식 관계를 저장하고 LOG, ANCESTORS, PATH를 계산한다."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator

from .models import CommandError, Commit


class CommitGraph:
    """해시로 커밋을 찾고, 각 부모에서 자식으로도 이동할 수 있게 기록한다."""

    def __init__(self) -> None:
        self.commits: dict[str, Commit] = {}
        self.children: dict[str, list[str]] = {}

    def get(self, commit_hash: str) -> Commit:
        if commit_hash not in self.commits:
            raise CommandError(f"Unknown commit: {commit_hash}")
        return self.commits[commit_hash]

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

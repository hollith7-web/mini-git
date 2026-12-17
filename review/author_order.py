"""4-3 설계 실험. 실제 Repository.log의 기본 동작은 변경하지 않는다."""

from collections.abc import Iterator

from mini_git.graph import CommitGraph
from mini_git.models import Commit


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

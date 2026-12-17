"""LOG와 BENCHMARK에서 사용하는 두 가지 안정 정렬."""

from __future__ import annotations

from collections.abc import Callable, Iterable
from typing import Any, TypeVar

# T는 정렬할 원소의 타입이다. LOG에서는 Commit, 성능 비교에서는 숫자가 된다.
T = TypeVar("T")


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


def insertion_sort(items: Iterable[T], *, key: Callable[[T], Any]) -> list[T]:
    """삽입 정렬. 앞부분의 정렬을 유지하며 원소를 하나씩 끼워 넣는다."""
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

"""BENCHMARK 명령으로 같은 입력에서 두 정렬의 실행 시간을 비교한다."""

from __future__ import annotations

from random import Random
from time import perf_counter

from .sorting import insertion_sort, merge_sort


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
            start = perf_counter()
            merged = merge_sort(items, key=int)
            merge_times.append(perf_counter() - start)

            start = perf_counter()
            inserted = insertion_sort(items, key=int)
            insertion_times.append(perf_counter() - start)
            if merged != inserted:
                raise RuntimeError("Sorting results differ")

        # 기본 5회라면 시간을 오름차순으로 정렬한 뒤 세 번째 값(인덱스 2)을 고른다.
        middle = repeats // 2
        merge_median = insertion_sort(merge_times, key=float)[middle]
        insertion_median = insertion_sort(insertion_times, key=float)[middle]
        print(f"{size:>9} {merge_median * 1000:>14.3f} {insertion_median * 1000:>16.3f}")

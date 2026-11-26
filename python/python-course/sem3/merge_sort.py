"""Сортировка слиянием (Merge Sort).

Алгоритм типа «разделяй и властвуй»:
1. Массив делится пополам до тех пор, пока не останутся части длиной 0–1.
2. Соседние отсортированные части сливаются в одну.

Сложность: O(n log n) в любом случае.
Доп. память: O(n).
Стабильность: да (сохраняет порядок равных элементов).
"""

from __future__ import annotations

import random
import time
from typing import List, TypeVar

T = TypeVar("T")


def merge_sort(arr: List[T]) -> List[T]:
    """Возвращает новую отсортированную копию списка."""
    if len(arr) <= 1:
        return list(arr)

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: List[T], right: List[T]) -> List[T]:
    """Сливает два отсортированных списка в один."""
    result: List[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


# ── Демонстрация и замеры времени ──────────────────────────────────────────

def _measure(label: str, data: List[int]) -> None:
    print(f"\n--- {label} ---")
    print(f"Размер: {len(data)}")
    if len(data) <= 20:
        print(f"До:    {data}")

    start = time.perf_counter()
    sorted_copy = merge_sort(data)
    elapsed = time.perf_counter() - start

    if len(data) <= 20:
        print(f"После: {sorted_copy}")
    print(f"Время: {elapsed:.6f} с")
    assert sorted_copy == sorted(data), "Сортировка выполнена неверно!"


def main() -> None:
    small_sorted = [1, 2, 3, 4, 5, 6, 7, 8]
    small_reversed = [8, 7, 6, 5, 4, 3, 2, 1]
    small_random = [5, 3, 8, 1, 9, 2, 7, 4, 6, 0]

    _measure("Отсортированный массив (малый)", small_sorted)
    _measure("Обратный порядок (малый)", small_reversed)
    _measure("Случайный массив (малый)", small_random)

    n = 50_000
    big_sorted = list(range(n))
    big_reversed = list(range(n, 0, -1))
    big_random = random.sample(range(n * 2), n)

    _measure("Отсортированный массив (большой)", big_sorted)
    _measure("Обратный порядок (большой)", big_reversed)
    _measure("Случайный массив (большой)", big_random)


if __name__ == "__main__":
    main()

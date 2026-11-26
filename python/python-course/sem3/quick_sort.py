"""Быстрая сортировка (Quick Sort).

Алгоритм типа «разделяй и властвуй»:
1. Выбирается опорный элемент (pivot).
2. Массив разбивается на части: меньше pivot, равные pivot, больше pivot.
3. Рекурсивно сортируются левая и правая части, затем склеиваются.

Сложность:
  - Средний случай: O(n log n).
  - Худший случай (без рандомизации pivot): O(n²) — на уже отсортированных
    или обратно отсортированных массивах.
Доп. память: O(log n) — глубина стека вызовов.
Стабильность: нет.

Рандомизация выбора pivot (median-of-three) защищает от худшего случая
на отсортированных данных.
"""

from __future__ import annotations

import random
import time
from typing import List, TypeVar

T = TypeVar("T")


def quick_sort(arr: List[T]) -> List[T]:
    """Возвращает новую отсортированную копию списка."""
    if len(arr) <= 1:
        return list(arr)
    return _quick_sort(arr, 0, len(arr))


def _quick_sort(arr: List[T], lo: int, hi: int) -> List[T]:
    if hi - lo <= 1:
        return list(arr[lo:hi])

    pivot = _choose_pivot(arr, lo, hi)
    less: List[T] = []
    equal: List[T] = []
    greater: List[T] = []

    for i in range(lo, hi):
        if arr[i] < pivot:
            less.append(arr[i])
        elif arr[i] == pivot:
            equal.append(arr[i])
        else:
            greater.append(arr[i])

    return _quick_sort_list(less) + equal + _quick_sort_list(greater)


def _quick_sort_list(arr: List[T]) -> List[T]:
    """Рекурсивная сортировка списка целиком."""
    if len(arr) <= 1:
        return list(arr)
    pivot = _choose_pivot_list(arr)
    less: List[T] = []
    equal: List[T] = []
    greater: List[T] = []
    for x in arr:
        if x < pivot:
            less.append(x)
        elif x == pivot:
            equal.append(x)
        else:
            greater.append(x)
    return _quick_sort_list(less) + equal + _quick_sort_list(greater)


def _choose_pivot(arr: List[T], lo: int, hi: int) -> T:
    """Median-of-three: медиана из первого, среднего и последнего элементов."""
    mid = (lo + hi - 1) // 2
    candidates = [arr[lo], arr[mid], arr[hi - 1]]
    candidates.sort()
    return candidates[1]


def _choose_pivot_list(arr: List[T]) -> T:
    mid = len(arr) // 2
    candidates = [arr[0], arr[mid], arr[-1]]
    candidates.sort()
    return candidates[1]


# ── Демонстрация и замеры времени ──────────────────────────────────────────

def _measure(label: str, data: List[int]) -> None:
    print(f"\n--- {label} ---")
    print(f"Размер: {len(data)}")
    if len(data) <= 20:
        print(f"До:    {data}")

    start = time.perf_counter()
    sorted_copy = quick_sort(data)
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

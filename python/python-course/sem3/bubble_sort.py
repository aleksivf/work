"""Пузырьковая сортировка (Bubble Sort).

Простейшая сортировка обменом: многократно проходим по массиву
и меняем местами соседние элементы, если они стоят в неправильном порядке.
После каждого прохода самый большой элемент «всплывает» в конец.

Сложность:
  - Лучший случай (уже отсортирован): O(n) — один проход без обменов.
  - Средний и худший случай: O(n²).
Доп. память: O(1).
Стабильность: да.
"""

from __future__ import annotations

import random
import time
from typing import List, TypeVar

T = TypeVar("T")


def bubble_sort(arr: List[T]) -> List[T]:
    """Возвращает новую отсортированную копию списка."""
    result = list(arr)
    n = len(result)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]
                swapped = True
        if not swapped:
            break
    return result


# ── Демонстрация и замеры времени ──────────────────────────────────────────

def _measure(label: str, data: List[int]) -> None:
    print(f"\n--- {label} ---")
    print(f"Размер: {len(data)}")
    if len(data) <= 20:
        print(f"До:    {data}")

    start = time.perf_counter()
    sorted_copy = bubble_sort(data)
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

    n = 5_000
    big_sorted = list(range(n))
    big_reversed = list(range(n, 0, -1))
    big_random = random.sample(range(n * 2), n)

    _measure("Отсортированный массив (большой)", big_sorted)
    _measure("Обратный порядок (большой)", big_reversed)
    _measure("Случайный массив (большой)", big_random)


if __name__ == "__main__":
    main()

"""Семинар: Оценка сложности алгоритмов (Big O).

По материалам Лекции 3 (Основы программирования на Python, НИЯУ МИФИ).

Структура:
  1. Основные классы сложности — O(1), O(log n), O(n), O(n log n), O(n^2), O(2^n)
  2. Бинарный поиск — пример O(log n)
  3. Правила комбинации алгоритмов
  4. Сложность рекурсивных алгоритмов
  5. Практические замеры времени для разных сложностей
"""

from __future__ import annotations

import random
import time
from typing import List, Optional


# ═══════════════════════════════════════════════════════════════════════════
# 1. ОСНОВНЫЕ КЛАССЫ СЛОЖНОСТИ — ПРИМЕРЫ КОДА
# ═══════════════════════════════════════════════════════════════════════════

def demo_complexity_classes() -> None:
    """Примеры кода для каждого класса сложности."""
    print("=== 1. КЛАССЫ СЛОЖНОСТИ ===\n")

    data = [1, 3, 5, 7, 9, 11, 13]

    # O(1) — константная: количество операций не зависит от n
    def first(data: List[int]) -> int:
        return data[0]

    print("O(1):  return data[0]")
    print(f"       first(data) = {first(data)}")
    print("       Доступ по индексу — всегда одна операция\n")

    # O(n) — линейная: один проход по данным
    def print_all(data: List[int]) -> None:
        for x in data:
            pass  # print(x)

    print("O(n):  for x in data: ...")
    print(f"       len(data)={len(data)} -> {len(data)} итераций\n")

    # O(n^2) — квадратичная: вложенные циклы
    def count_pairs(data: List[int]) -> int:
        count = 0
        for x in data:
            for y in data:
                count += 1
        return count

    print("O(n^2): for x in data: for y in data: ...")
    print(f"        count_pairs(data) = {count_pairs(data)} (n={len(data)}, n^2={len(data)**2})\n")

    # O(n^3) — кубическая: тройной вложенный цикл
    print("O(n^3): for x: for y: for z: ...")
    print("        n=7 -> 343 операций\n")

    # O(2^n) — экспоненциальная: перебор всех подмножеств
    def count_subsets(n: int) -> int:
        if n == 0:
            return 1
        return 2 * count_subsets(n - 1)

    print("O(2^n): перебор всех подмножеств")
    print(f"        n=10 -> {count_subsets(10)} подмножеств\n")

    # O(n!) — факториальная: перебор всех перестановок
    def factorial(n: int) -> int:
        if n <= 1:
            return 1
        return n * factorial(n - 1)

    print("O(n!): перебор всех перестановок")
    print(f"       n=7 -> {factorial(7)} перестановок\n")


# ═══════════════════════════════════════════════════════════════════════════
# 2. БИНАРНЫЙ ПОИСК — O(log n)
# ═══════════════════════════════════════════════════════════════════════════

def binary_search(arr: List[int], target: int) -> int:
    """Бинарный поиск. Возвращает индекс target или -1.

    Сложность: O(log n) — на каждом шаге диапазон уменьшается вдвое.
    Требование: массив должен быть отсортирован.
    """
    left = 0
    right = len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def demo_binary_search() -> None:
    print("=== 2. БИНАРНЫЙ ПОИСК O(log n) ===\n")

    arr = [1, 3, 5, 7, 9, 11, 13]
    target = 11

    print(f"Массив: {arr}")
    print(f"Ищем: {target}")
    print("Шаг 1. ищем в [1, 3, 5, 7, 9, 11, 13], центр = 7 -> правая половина")
    print("Шаг 2. ищем в [9, 11, 13], центр = 11 -> нашли!\n")

    idx = binary_search(arr, target)
    print(f"Результат: индекс {idx}")

    # Поиск отсутствующего элемента
    idx2 = binary_search(arr, 8)
    print(f"Поиск 8: {idx2} (нет в массиве)\n")

    # Сколько шагов для большого массива?
    big = list(range(1_000_000))
    n = len(big)
    steps = 0
    lo, hi = 0, n - 1
    while lo <= hi:
        steps += 1
        mid = (lo + hi) // 2
        if big[mid] == 999_999:
            break
        elif big[mid] < 999_999:
            lo = mid + 1
        else:
            hi = mid - 1
    print(f"Массив из {n:,} элементов: бинарный поиск за {steps} шагов")
    print(f"Для сравнения: линейный поиск занял бы до {n:,} шагов")
    print(f"log2({n:,}) = {n.bit_length() - 1} (теоретическая оценка)")


# ═══════════════════════════════════════════════════════════════════════════
# 3. ПРАВИЛА КОМБИНАЦИИ АЛГОРИТМОВ
# ═══════════════════════════════════════════════════════════════════════════

def demo_combination_rules() -> None:
    """Правила оценки сложности для комбинаций алгоритмов."""
    print("\n=== 3. ПРАВИЛА КОМБИНАЦИИ ===\n")

    print("Правило 1: Последовательное выполнение")
    print("  f(n) + g(n) -> O(max(f(n), g(n)))")
    print("  for x in data: ...   # O(n)")
    print("  for y in data: ...   # O(n)")
    print("  Итого: O(n) + O(n) = O(n)\n")

    print("Правило 2: Вложенные конструкции")
    print("  f(n) * g(n) -> O(f(n) * g(n))")
    print("  for x in data:       # O(n)")
    print("      for y in data:   # O(n)")
    print("  Итого: O(n) * O(n) = O(n^2)\n")

    print("Правило 3: Константы отбрасываются")
    print("  O(2n + 3) -> O(n)")
    print("  O(5n^2 + n) -> O(n^2)\n")

    print("Правило 4: Берём максимальный порядок")
    print("  O(n^2 + n log n + n) -> O(n^2)\n")

    # Практический пример
    data = list(range(100))

    def combined_example(data: List[int]) -> int:
        total = 0
        # O(n)
        for x in data:
            total += x
        # O(n^2)
        for x in data:
            for y in data:
                total += x * y
        return total

    print("Практический пример:")
    print("  Сначала O(n) цикл, потом O(n^2) цикл")
    print("  Итого: O(n) + O(n^2) = O(n^2)")


# ═══════════════════════════════════════════════════════════════════════════
# 4. СЛОЖНОСТЬ РЕКУРСИВНЫХ АЛГОРИТМОВ
# ═══════════════════════════════════════════════════════════════════════════

def demo_recursive_complexity() -> None:
    """Оценка сложности рекурсивных алгоритмов через рекуррентные соотношения."""
    print("\n=== 4. СЛОЖНОСТЬ РЕКУРСИИ ===\n")

    # Пример 1: T(n) = T(n-1) + O(1) -> O(n)
    def f_linear(n: int) -> None:
        if n <= 1:
            return
        f_linear(n - 1)

    print("Пример 1: f(n-1) один вызов, задача уменьшается на 1")
    print("  T(n) = T(n-1) + O(1) -> O(n)")
    print("  (как линейный цикл)\n")

    # Пример 2: T(n) = T(n/2) + O(1) -> O(log n)
    def f_log(n: int) -> None:
        if n <= 1:
            return
        f_log(n // 2)

    print("Пример 2: f(n//2) один вызов, задача уменьшается вдвое")
    print("  T(n) = T(n/2) + O(1) -> O(log n)")
    print("  (как бинарный поиск)\n")

    # Пример 3: T(n) = 2*T(n-1) + O(1) -> O(2^n)
    def f_exp(n: int) -> None:
        if n <= 1:
            return
        f_exp(n - 1)
        f_exp(n - 1)

    print("Пример 3: f(n-1) ДВА вызова")
    print("  T(n) = 2*T(n-1) + O(1) -> O(2^n)")
    print("  Каждый вызов порождает 2 новых -> дерево растёт экспоненциально\n")

    # Пример 4: T(n) = 2*T(n/2) + O(n) -> O(n log n)  (merge sort)
    print("Пример 4: merge sort")
    print("  T(n) = 2*T(n/2) + O(n) -> O(n log n)")
    print("  Два рекурсивных вызова на половину + слияние за O(n)\n")

    # Демонстрация дерева вызовов для примера 3
    print("Дерево вызовов для f(n-1) + f(n-1), n=4:")
    print("  f(4)")
    print("  /    \\")
    print("  f(3)  f(3)")
    print("  / \\    / \\")
    print("  f(2) f(2) f(2) f(2)")
    print("  /\\   /\\   /\\   /\\")
    print("  ...  ...  ...  ...")
    print("  Всего вызовов: 2^4 = 16")


# ═══════════════════════════════════════════════════════════════════════════
# 5. ПРАКТИЧЕСКИЕ ЗАМЕРЫ ВРЕМЕНИ
# ═══════════════════════════════════════════════════════════════════════════

def _measure(label: str, func, *args) -> None:
    start = time.perf_counter()
    func(*args)
    elapsed = time.perf_counter() - start
    print(f"  {label:30s} {elapsed:.6f} с")


def demo_timing() -> None:
    """Практические замеры для разных классов сложности."""
    print("\n=== 5. ЗАМЕРЫ ВРЕМЕНИ ===\n")

    # Линейный поиск vs бинарный поиск
    print("Линейный поиск O(n) vs Бинарный поиск O(log n):\n")
    for n in [10_000, 100_000, 1_000_000]:
        data = list(range(n))
        target = n - 1  # худший случай для линейного

        _measure(f"linear n={n:>9,}", lambda d, t: t in d, data, target)
        _measure(f"binary n={n:>9,}", binary_search, data, target)
        print()

    # O(n) vs O(n^2) vs O(n log n)
    print("O(n) vs O(n log n) vs O(n^2):\n")

    def o_n(data):
        for x in data:
            pass

    def o_n_squared(data):
        for x in data:
            for y in data:
                pass

    def o_n_log_n(data):
        data_sorted = sorted(data)

    for n in [1_000, 5_000, 10_000]:
        data = list(range(n))
        random.shuffle(data)

        print(f"  n = {n:,}")
        _measure(f"    O(n)", o_n, data)
        _measure(f"    O(n log n)", o_n_log_n, data)
        if n <= 5_000:
            _measure(f"    O(n^2)", o_n_squared, data)
        else:
            print(f"    O(n^2)               пропускаем (слишком долго)")
        print()


# ═══════════════════════════════════════════════════════════════════════════
# 6. СВОДНАЯ ТАБЛИЦА КЛАССОВ СЛОЖНОСТИ
# ═══════════════════════════════════════════════════════════════════════════

def demo_summary() -> None:
    print("=== 6. СВОДНАЯ ТАБЛИЦА ===\n")
    print("  Класс       | Название              | Пример")
    print("  ------------|-----------------------|---------------------------")
    print("  O(1)        | Константная           | data[0]")
    print("  O(log n)    | Логарифмическая       | бинарный поиск")
    print("  O(n)        | Линейная              | один цикл по массиву")
    print("  O(n log n)  | Линейно-логарифм.     | merge sort, quick sort")
    print("  O(n^2)      | Квадратичная          | вложенные циклы, bubble sort")
    print("  O(n^3)      | Кубическая            | тройной вложенный цикл")
    print("  O(2^n)      | Экспоненциальная      | перебор подмножеств")
    print("  O(n!)       | Факториальная         | перебор перестановок")
    print()
    print("  n=10:     O(1)=1  O(log n)=4  O(n)=10  O(n^2)=100  O(2^n)=1024  O(n!)=3628800")
    print("  n=100:    O(1)=1  O(log n)=7  O(n)=100 O(n^2)=10k  O(2^n)=10^30")
    print("  n=1000:   O(1)=1  O(log n)=10 O(n)=1k  O(n^2)=1M   O(2^n)=10^301")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_complexity_classes()
    demo_binary_search()
    demo_combination_rules()
    demo_recursive_complexity()
    demo_timing()
    demo_summary()


if __name__ == "__main__":
    main()

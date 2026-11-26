"""Списки, срезы и генераторы в Python.

Файл-конспект для студентов: базовые и продвинутые операции
со списками, срезами (slices) и генераторами (comprehensions и generator expressions).
"""

from __future__ import annotations

from copy import deepcopy, copy


# ═══════════════════════════════════════════════════════════════════════════
# 1. СПИСКИ (list)
# ═══════════════════════════════════════════════════════════════════════════

def demo_lists() -> None:
    """Создание, добавление, удаление, поиск."""
    print("=== СПИСКИ ===\n")

    # Создание
    a = [1, 2, 3]
    b = list(range(2,5))          # [0, 1, 2, 3, 4]
    c = [0] * 4                 # [0, 0, 0, 0]

    print(f"Создание: {a}, {b}, {c}")

    d = c.copy()

    e = [a, b, c]
    g = e.copy()
    f = deepcopy(g)
    print(f"Создание: {d}, {e}, {g}, {f}")
    c = b
    c[2] = "adsf"
    print(f"Изменение a,b,c: {a}, {b}, {c}")
    print(f"Изменение d,e,g: {d}, {e}, {g}, {f}")


    # Добавление
    a.append(4)                 # [1, 2, 3, 4]      — в конец
    a.insert(0, 0)             # [0, 1, 2, 3, 4]    — по индексу
    a.extend([5, 6])           # [0, 1, 2, 3, 4, 5, 6]
    aa = a + [5,6]
    print(f"После добавлений: {a}, {aa}")

    # Удаление
    a.pop()                     # удаляет последний → 6
    a.pop(0)                    # удаляет по индексу → 0
    a.remove(3)                 # удаляет по значению (первое совпадение)
    print(f"После удалений: {a}")

    # Поиск
    nums = [10, 20, 30, 20]
    print(f"index(20) = {nums.index(20)}")    # 1 — индекс первого вхождения
    print(f"count(20) = {nums.count(20)}")    # 2 — количество вхождений
    print(f"20 in nums: {20 in nums}")        # True
    print(len(nums))

    # Сортировка и разворот
    nums.sort(reverse=True)     # на месте
    print(f"sort(reverse): {nums}")
    nums.reverse()              # на месте
    print(f"reverse: {nums}")

    # Копирование
    copy1 = nums.copy()
    copy2 = nums[:]
    copy3 = list(nums)
    print(f"Копии: {copy1}, {copy2}, {copy3}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. СРЕЗЫ (slices)
# ═══════════════════════════════════════════════════════════════════════════

def demo_slices() -> None:
    """Синтаксис срезов: lst[start:stop:step]."""
    print("\n=== СРЕЗЫ ===\n")

    lst = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"Исходный: {lst}")

    # Базовые срезы
    print(f"lst[2:5]     = {lst[2:5]}")      # [2, 3, 4]       — с 2 до 5 (не вкл.)
    print(f"lst[:5]      = {lst[:5]}")       # [0, 1, 2, 3, 4] — с начала до 5
    print(f"lst[5:]      = {lst[5:]}")       # [5, 6, 7, 8, 9] — с 5 до конца
    print(f"lst[:]       = {lst[:]}")        # копия всего списка

    # С шагом
    print(f"lst[::2]     = {lst[::2]}")      # [0, 2, 4, 6, 8] — каждый 2-й
    print(f"lst[1::2]    = {lst[1::2]}")     # [1, 3, 5, 7, 9] — нечётные индексы
    print(f"lst[::-1]    = {lst[::-1]}")     # разворот списка
    print(f"lst[::-2]    = {lst[::-2]}")     # [9, 7, 5, 3, 1] — обратно с шагом 2

    # Отрицательные индексы
    print(f"lst[-1]      = {lst[-1]}")       # 9 — последний
    print(f"lst[-3:]     = {lst[-3:]}")      # [7, 8, 9] — последние 3
    print(f"lst[-3:-1]   = {lst[-3:-1]}")    # [7, 8]

    # Изменение через срез
    lst[2:5] = [20, 30, 40]
    print(f"После lst[2:5] = [20,30,40]: {lst}")

    # Удаление через срез
    lst_copy = lst[:]
    del lst_copy[2:5]
    print(f"После del[2:5]: {lst_copy}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. ГЕНЕРАТОРЫ СПИСКОВ, МНОЖЕСТВ, СЛОВАРЕЙ (comprehensions)
# ═══════════════════════════════════════════════════════════════════════════

def demo_comprehensions() -> None:
    print("\n=== COMPREHENSIONS ===\n")

    # List comprehension — генератор списка
    squares = [x ** 2 for x in range(1, 6)]
    print(f"Квадраты: {squares}")                          # [1, 4, 9, 16, 25]

    # С условием (filter)
    evens = [x for x in range(1, 11) if x % 2 == 0]
    print(f"Чётные: {evens}")                              # [2, 4, 6, 8, 10]

    # С условием if-else (ternary)
    labels = ["чёт" if x % 2 == 0 else "нечет" for x in range(1, 6)]
    print(f"Метки: {labels}")                              # ['нечет', 'чёт', ...]

    # Вложенные циклы
    pairs = [(x, y) for x in range(2) for y in range(2)]
    print(f"Пары: {pairs}")                                # [(0,0), (0,1), (1,0), (1,1)]

    # Set comprehension — генератор множества
    unique = {x % 3 for x in range(10)}
    asdfadsf = dict(a=8,u=7)
    print(asdfadsf["a"])
    print(asdfadsf)
    print(f"Уникальные остатки: {unique}")                 # {0, 1, 2}

    # Dict comprehension — генератор словаря
    square_map = {x: x ** 2 for x in range(1, 5)}
    print(f"Словарь квадратов: {square_map}")              # {1: 1, 2: 4, 3: 9, 4: 16}


# ═══════════════════════════════════════════════════════════════════════════
# 4. ГЕНЕРАТОРНЫЕ ВЫРАЖЕНИЯ (generator expressions)
# ═══════════════════════════════════════════════════════════════════════════

def demo_genexpr() -> None:
    """Generator expression — как list comprehension, но без хранения в памяти."""
    print("\n=== GENERATOR EXPRESSIONS ===\n")

    # list comprehension — создаёт весь список в памяти
    squares_list = [x ** 2 for x in range(5)]
    print(f"list:  {squares_list}, type={type(squares_list).__name__}")

    # generator expression — (круглые скобки) — создаёт значения по одному
    squares_gen = (x ** 2 for x in range(5))
    print(f"gen:   {squares_gen}, type={type(squares_gen).__name__}")

    # Итерация
    print("Итерация:", end=" ")
    for val in squares_gen:
        print(val, end=" ")
    print()

    # Генератор можно пройти только один раз!
    squares_gen2 = (x ** 2 for x in range(3))
    print(f"Первый проход: {list(squares_gen2)}")   # [0, 1, 4]
    print(f"Второй проход: {list(squares_gen2)}")   # [] — пусто!

    # Практичное применение: sum, max, min без создания списка
    total = sum(x ** 2 for x in range(1, 101))
    print(f"sum квадратов 1..100 = {total}")

    # Экономия памяти
    import sys
    big_list = [x for x in range(10_000)]
    big_gen = (x for x in range(10_000))
    print(f"Размер списка: {sys.getsizeof(big_list)} байт")
    print(f"Размер генератора: {sys.getsizeof(big_gen)} байт")


# ═══════════════════════════════════════════════════════════════════════════
# 5. ГЕНЕРАТОРНЫЕ ФУНКЦИИ (yield)
# ═══════════════════════════════════════════════════════════════════════════

def demo_generator_functions() -> None:
    """Функция с yield возвращает генератор, а не список."""
    print("\n=== ГЕНЕРАТОРНЫЕ ФУНКЦИИ (yield) ===\n")

    def fibonacci(n: int):
        """Генерирует n чисел Фибоначчи."""
        a, b = 0, 1
        for _ in range(n):
            yield a
            a, b = b, a + b

    fib = fibonacci(10)
    print(f"fibonacci(10): {list(fib)}")

    def countdown(start: int):
        """Обратный отсчёт — пример генератора с состоянием."""
        while start > 0:
            yield start
            start -= 1

    print(f"countdown(5): {list(countdown(5))}")

    # Бесконечный генератор (нужно ограничить извне)
    def natural_numbers():
        n = 1
        while True:
            yield n
            n += 1

    nat = natural_numbers()
    first_five = [next(nat) for _ in range(5)]
    print(f"Первые 5 натуральных: {first_five}")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    demo_lists()
    demo_slices()
    demo_comprehensions()
    demo_genexpr()
    demo_generator_functions()

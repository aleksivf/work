"""Семинар: Функции и декораторы.

По материалам Лекции 2 (Основы программирования на Python, НИЯУ МИФИ).

Структура:
  1. Базовые функции и композиция
  2. Аргументы: позиционные, именованные, по умолчанию
  3. *args и **kwargs
  4. Функции как объекты первого класса
  5. Списки и словари функций
  6. map()
  7. Декораторы: основы
  8. Декоратор с *args, **kwargs
  9. count_calls — счётчик вызовов (nonlocal)
  10. log — декоратор логирования и functools.wraps
"""

from __future__ import annotations

import functools
from typing import Any, Callable


# ═══════════════════════════════════════════════════════════════════════════
# 1. БАЗОВЫЕ ФУНКЦИИ И КОМПОЗИЦИЯ
# ═══════════════════════════════════════════════════════════════════════════

def say_hello() -> None:
    """Печать приветствия."""
    print("Hello!")


def add(a: int, b: int) -> int:
    """Сложение двух чисел."""
    return a + b


def square(x: int) -> int:
    """Возведение в квадрат."""
    return x ** 2


def double(x: int) -> int:
    """Удвоение."""
    return x * 2


def demo_basic_functions() -> None:
    """Базовые функции и композиция."""
    print("=== 1. БАЗОВЫЕ ФУНКЦИИ И КОМПОЗИЦИЯ ===\n")

    say_hello()
    print(f"add(2, 3) = {add(2, 3)}")
    print(f"square(4) = {square(4)}")

    # Композиция — результат одной функции передаётся в другую
    result = double(square(3))       # square(3)=9, double(9)=18
    print(f"\ndouble(square(3)) = {result}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. АРГУМЕНТЫ: ПОЗИЦИОННЫЕ, ИМЕНОВАННЫЕ, ПО УМОЛЧАНИЮ
# ═══════════════════════════════════════════════════════════════════════════

def greet(name: str, age: int = 20, greeting: str = "Hello") -> str:
    """Функция с позиционными и именованными аргументами и значениями по умолчанию."""
    return f"{greeting}, {name}! Тебе {age}."


def demo_arguments() -> None:
    """Позиционные, именованные аргументы и значения по умолчанию."""
    print("\n=== 2. АРГУМЕНТЫ ===\n")

    # Позиционные аргументы
    print(f"greet('Alice', 20) = {greet('Alice', 20)}")

    # Именованные аргументы — порядок не важен
    print(f"greet(name='Alice', age=20) = {greet(name='Alice', age=20)}")
    print(f"greet(age=20, name='Alice') = {greet(age=20, name='Alice')}")

    # Значения по умолчанию
    print(f"greet('Alice') = {greet('Alice')}")
    print(f"greet('Alice', greeting='Hi') = {greet('Alice', greeting='Hi')}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. *ARGS И **KWARGS
# ═══════════════════════════════════════════════════════════════════════════

def print_numbers(*args: int) -> None:
    """Принимает произвольное количество позиционных аргументов."""
    print(f"  args = {args}, type = {type(args).__name__}")
    print(f"  sum = {sum(args)}")


def print_info(**kwargs: str) -> None:
    """Принимает произвольное количество именованных аргументов."""
    print(f"  kwargs = {kwargs}, type = {type(kwargs).__name__}")
    for key, value in kwargs.items():
        print(f"  {key} = {value}")


def demo_args_kwargs() -> None:
    """*args и **kwargs."""
    print("\n=== 3. *ARGS И **KWARGS ===\n")

    print("print_numbers(1, 2, 3, 4):")
    print_numbers(1, 2, 3, 4)

    print("\nprint_info(name='Alice', city='Moscow'):")
    print_info(name="Alice", city="Moscow")

    # Комбинация *args и **kwargs
    def mixed(a: int, *args: int, **kwargs: int) -> None:
        print(f"  a={a}, args={args}, kwargs={kwargs}")

    print("\nmixed(1, 2, 3, x=10, y=20):")
    mixed(1, 2, 3, x=10, y=20)


# ═══════════════════════════════════════════════════════════════════════════
# 4. ФУНКЦИИ КАК ОБЪЕКТЫ ПЕРВОГО КЛАССА
# ═══════════════════════════════════════════════════════════════════════════

def apply_function(func: Callable[[int], int], value: int) -> int:
    """Принимает функцию и применяет её к значению."""
    return func(value)


def demo_first_class() -> None:
    """Функции как объекты первого класса."""
    print("\n=== 4. ФУНКЦИИ КАК ОБЪЕКТЫ ===\n")

    # Функцию можно присвоить переменной
    f = say_hello
    print("f = say_hello")
    f()

    # Функцию можно передать как аргумент
    print(f"\napply_function(square, 5) = {apply_function(square, 5)}")
    print(f"apply_function(double, 5) = {apply_function(double, 5)}")

    # Функцию можно вернуть из другой функции
    def make_multiplier(n: int) -> Callable[[int], int]:
        def multiply(x: int) -> int:
            return x * n
        return multiply

    times3 = make_multiplier(3)
    print(f"\nmake_multiplier(3)(10) = {times3(10)}")


# ═══════════════════════════════════════════════════════════════════════════
# 5. СПИСКИ И СЛОВАРИ ФУНКЦИЙ
# ═══════════════════════════════════════════════════════════════════════════

def subtract(a: int, b: int) -> int:
    return a - b


def multiply(a: int, b: int) -> int:
    return a * b


def demo_function_collections() -> None:
    """Списки и словари функций."""
    print("\n=== 5. СПИСКИ И СЛОВАРИ ФУНКЦИЙ ===\n")

    # Список функций
    operations_list: list[Callable[[int, int], int]] = [add, subtract, multiply]
    a, b = 10, 3
    print(f"a={a}, b={b}")
    for op in operations_list:
        print(f"  {op.__name__}({a}, {b}) = {op(a, b)}")

    # Словарь функций
    operations_dict: dict[str, Callable[[int, int], int]] = {
        "+": add,
        "-": subtract,
        "*": multiply,
    }
    print("\noperations_dict:")
    for symbol, op in operations_dict.items():
        print(f"  {symbol} -> {op.__name__}, result = {op(a, b)}")


# ═══════════════════════════════════════════════════════════════════════════
# 6. MAP()
# ═══════════════════════════════════════════════════════════════════════════

def demo_map() -> None:
    """map() — применение функции к каждому элементу."""
    print("\n=== 6. MAP() ===\n")

    numbers = [1, 2, 3, 4, 5]

    # map возвращает итератор
    result = map(square, numbers)
    print(f"map(square, numbers) = {result}")
    print(f"type = {type(result).__name__}")
    print(f"list(map(square, numbers)) = {list(result)}")

    # map с lambda
    cubes = list(map(lambda x: x ** 3, numbers))
    print(f"list(map(lambda x: x**3, numbers)) = {cubes}")

    # map с двумя итераторами
    a_list = [1, 2, 3]
    b_list = [10, 20, 30]
    sums = list(map(add, a_list, b_list))
    print(f"list(map(add, [1,2,3], [10,20,30])) = {sums}")


# ═══════════════════════════════════════════════════════════════════════════
# 7. ДЕКОРАТОРЫ: ОСНОВЫ
# ═══════════════════════════════════════════════════════════════════════════

def simple_decorator(func: Callable[[], None]) -> Callable[[], None]:
    """Простой декоратор без аргументов."""
    def wrapper() -> None:
        print(f"  [до] {func.__name__}")
        func()
        print(f"  [после] {func.__name__}")
    return wrapper


@simple_decorator
def greet_decorated() -> None:
    print("  Привет!")


def demo_decorators_basics() -> None:
    """Декораторы: основы, синтаксис @."""
    print("\n=== 7. ДЕКОРАТОРЫ: ОСНОВЫ ===\n")

    # Вызов декорированной функции
    print("вызов @simple_decorator greet_decorated():")
    greet_decorated()

    # Ручное применение декоратора
    def bare_func() -> None:
        print("  голая функция")

    print("\nручное применение simple_decorator(bare_func)():")
    simple_decorator(bare_func)()


# ═══════════════════════════════════════════════════════════════════════════
# 8. ДЕКОРАТОР С *ARGS, **KWARGS
# ═══════════════════════════════════════════════════════════════════════════

def universal_decorator(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор, работающий с любыми аргументами."""
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"  вызов {func.__name__}(args={args}, kwargs={kwargs})")
        result = func(*args, **kwargs)
        print(f"  результат {func.__name__} = {result}")
        return result
    return wrapper


@universal_decorator
def compute(a: int, b: int, *, op: str = "add") -> int:
    if op == "add":
        return a + b
    return a * b


def demo_decorator_args() -> None:
    """Декоратор с *args, **kwargs."""
    print("\n=== 8. ДЕКОРАТОР С *ARGS, **KWARGS ===\n")

    print("compute(2, 3):")
    compute(2, 3)

    print("\ncompute(2, 3, op='mul'):")
    compute(2, 3, op="mul")


# ═══════════════════════════════════════════════════════════════════════════
# 9. COUNT_CALLS — СЧЁТЧИК ВЫЗОВОВ (NONLOCAL)
# ═══════════════════════════════════════════════════════════════════════════

def count_calls(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор-счётчик: считает количество вызовов через nonlocal."""
    count = 0

    def wrapper(*args: Any, **kwargs: Any) -> Any:
        nonlocal count
        count += 1
        print(f"  вызов #{count} функции {func.__name__}")
        return func(*args, **kwargs)

    return wrapper


@count_calls
def factorial(n: int) -> int:
    """Факториал (итеративно)."""
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def demo_count_calls() -> None:
    """count_calls — счётчик вызовов с nonlocal."""
    print("\n=== 9. COUNT_CALLS (NONLOCAL) ===\n")

    print(f"factorial(5) = {factorial(5)}")
    print(f"factorial(3) = {factorial(3)}")
    print(f"factorial(7) = {factorial(7)}")


# ═══════════════════════════════════════════════════════════════════════════
# 10. LOG — ДЕКОРАТОР ЛОГИРОВАНИЯ И FUNCTOOLS.WRAPS
# ═══════════════════════════════════════════════════════════════════════════

def log_without_wraps(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор логирования БЕЗ functools.wraps — __name__ теряется."""
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"  [LOG] начало {func.__name__}")
        result = func(*args, **kwargs)
        print(f"  [LOG] конец {func.__name__}")
        return result
    return wrapper


def log(func: Callable[..., Any]) -> Callable[..., Any]:
    """Декоратор логирования С functools.wraps — __name__ сохраняется."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        print(f"  [LOG] начало {func.__name__}")
        result = func(*args, **kwargs)
        print(f"  [LOG] конец {func.__name__}")
        return result
    return wrapper


@log_without_wraps
def process_data_no_wraps(x: int) -> int:
    """Обработка данных (без wraps)."""
    return x * 2


@log
def process_data(x: int) -> int:
    """Обработка данных (с wraps)."""
    return x * 2


def demo_log_wraps() -> None:
    """log декоратор и functools.wraps."""
    print("\n=== 10. LOG И FUNCTOOLS.WRAPS ===\n")

    print("--- без functools.wraps ---\n")
    print(f"process_data_no_wraps(5) = {process_data_no_wraps(5)}")
    print(f"__name__ = {process_data_no_wraps.__name__}")   # wrapper
    print(f"__doc__  = {process_data_no_wraps.__doc__!r}")  # None

    print("\n--- с functools.wraps ---\n")
    print(f"process_data(5) = {process_data(5)}")
    print(f"__name__ = {process_data.__name__}")            # process_data
    print(f"__doc__  = {process_data.__doc__!r}")           # сохранён

    print("\nВывод: всегда используйте @functools.wraps в декораторах,")
    print("чтобы сохранить __name__, __doc__ и другие атрибуты функции.")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_basic_functions()
    demo_arguments()
    demo_args_kwargs()
    demo_first_class()
    demo_function_collections()
    demo_map()
    demo_decorators_basics()
    demo_decorator_args()
    demo_count_calls()
    demo_log_wraps()


if __name__ == "__main__":
    main()

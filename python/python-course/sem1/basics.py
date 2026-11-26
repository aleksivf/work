"""Семинар: Основы Python — типы данных, строки, функции, классы.

По материалам Лекции 1 (Основы программирования на Python, НИЯУ МИФИ).

Структура:
  1. Переменные и подсказки типов (type hints)
  2. Строки — индексация, срезы, методы
  3. Изменяемые типы и id() — ссылочность
  4. Функции — def, return, аргументы
  5. Классы — __init__, методы, наследование
  6. Изменяемые свойства классов — ловушка class-level атрибутов
"""

from __future__ import annotations

from typing import Dict, List, Tuple


# ═══════════════════════════════════════════════════════════════════════════
# 1. ПЕРЕМЕННЫЕ И ПОДСКАЗКИ ТИПОВ
# ═══════════════════════════════════════════════════════════════════════════

def demo_type_hints() -> None:
    """Объявление переменных с подсказками типов."""
    print("=== 1. ПЕРЕМЕННЫЕ И TYPE HINTS ===\n")

    x: int = 1
    y: str = "строка"
    lst: List[int] = [1, 2, 3]
    t: Tuple[str, ...] = ("строка1", "строка2")
    d: Dict[str, int | str] = {
        "ключ_для_числа": 1,
        "ключ_для_строки": "значение",
    }

    print(f"  x = {x}          (тип {type(x).__name__})")
    print(f"  y = {y!r}       (тип {type(y).__name__})")
    print(f"  lst = {lst}      (тип {type(lst).__name__})")
    print(f"  t = {t}  (тип {type(t).__name__})")
    print(f"  d = {d}")

    # Python не запрещает присвоить другой тип, но IDE/линтер предупредит
    print("\n  Важно: type hints не enforced runtime — это подсказки для")
    print("  разработчика и инструментов (IDE, mypy).")


# ═══════════════════════════════════════════════════════════════════════════
# 2. СТРОКИ — ИНДЕКСАЦИЯ, СРЕЗЫ, МЕТОДЫ
# ═══════════════════════════════════════════════════════════════════════════

def demo_strings() -> None:
    """Манипуляции со строками: индексация, срезы, методы."""
    print("\n=== 2. СТРОКИ ===\n")

    text = "Python"

    # Индексация
    print("Индексация:")
    print(f"  text[0]  = {text[0]!r}   # первый символ")
    print(f"  text[1]  = {text[1]!r}   # второй символ")
    print(f"  text[-1] = {text[-1]!r}   # последний символ")
    print(f"  len(text) = {len(text)}")

    # Срезы
    print("\nСрезы:")
    print(f"  text[0:3]  = {text[0:3]!r}   # с 0 до 3 (не вкл.)")
    print(f"  text[:3]   = {text[:3]!r}")
    print(f"  text[3:]   = {text[3:]!r}")
    print(f"  text[::-1] = {text[::-1]!r}   # разворот")

    # Методы регистра
    print("\nМетоды регистра:")
    t = "Hello Python"
    print(f"  '{t}'.upper()       = {t.upper()!r}")
    print(f"  '{t}'.lower()       = {t.lower()!r}")
    print(f"  '{t}'.capitalize()  = {t.capitalize()!r}")
    print(f"  '{t}'.title()       = {t.title()!r}")

    # strip / lstrip / rstrip
    print("\nУдаление пробелов:")
    s = " Hello Python "
    print(f"  '{s}'.strip()   = {s.strip()!r}")
    print(f"  '{s}'.lstrip()  = {s.lstrip()!r}")
    print(f"  '{s}'.rstrip()  = {s.rstrip()!r}")

    # Конкатенация и f-strings
    print("\nКонкатенация и f-strings:")
    name = "Андрей"
    age = 25
    print(f"  f'Меня зовут {{name}}, мне {{age}}' = 'Меня зовут {name}, мне {age}'")
    print(f"  'a' + 'b' = {'a' + 'b'!r}")
    print(f"  'ab' * 3  = {'ab' * 3!r}")

    # split / join
    print("\nsplit / join:")
    parts = "a,b,c,d".split(",")
    print(f"  'a,b,c,d'.split(',') = {parts}")
    print(f"  '-'.join(parts)      = {'-'.join(parts)!r}")

    # in / find / replace
    print("\nПоиск и замена:")
    print(f"  'Py' in 'Python'       = {'Py' in 'Python'}")
    print(f"  'Python'.find('th')    = {'Python'.find('th')}")
    print(f"  'Python'.find('xyz')   = {'Python'.find('xyz')}  # -1 = не найдено")
    print(f"  'Python'.replace('th', 'TH') = {'Python'.replace('th', 'TH')!r}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. ИЗМЕНЯЕМЫЕ ТИПЫ И id()
# ═══════════════════════════════════════════════════════════════════════════

def demo_mutable_id() -> None:
    """Изменяемые типы: list сохраняет id при изменении, но не при пересоздании."""
    print("\n=== 3. ИЗМЕНЯЕМЫЕ ТИПЫ И id() ===\n")

    # append — тот же объект
    numbers = [1, 2, 3]
    old_id = id(numbers)
    numbers.append(4)
    print(f"  numbers = [1, 2, 3]")
    print(f"  numbers.append(4)")
    print(f"  id не изменился: {id(numbers) == old_id}   # изменяем in-place")

    # Присвоение нового списка — другой объект
    numbers = [1, 2, 3]
    old_id = id(numbers)
    numbers = [1, 2, 3, 4]
    print(f"\n  numbers = [1, 2, 3]")
    print(f"  numbers = [1, 2, 3, 4]   # новый объект!")
    print(f"  id изменился: {id(numbers) != old_id}")

    # Ссылочность: две переменные на один объект
    a = [1, 2, 3]
    b = a
    b.append(4)
    print(f"\n  a = [1, 2, 3]")
    print(f"  b = a          # b ссылается на тот же объект")
    print(f"  b.append(4)")
    print(f"  a = {a}        # a тоже изменилось!")
    print(f"  a is b: {a is b}")

    # copy — независимая копия
    a = [1, 2, 3]
    b = a.copy()
    b.append(4)
    print(f"\n  a = [1, 2, 3]")
    print(f"  b = a.copy()   # независимая копия")
    print(f"  b.append(4)")
    print(f"  a = {a}   # a не изменилось")
    print(f"  a is b: {a is b}")

    # Неизменяемые типы: int, str, tuple
    s = "Hello"
    old_id = id(s)
    s = s + " World"
    print(f"\n  Строки неизменяемы:")
    print(f"  s = 'Hello'")
    print(f"  s = s + ' World'  # создан новый объект")
    print(f"  id изменился: {id(s) != old_id}")


# ═══════════════════════════════════════════════════════════════════════════
# 4. ФУНКЦИИ
# ═══════════════════════════════════════════════════════════════════════════

def is_adult(age: int) -> bool:
    """Проверка совершеннолетия."""
    return age >= 18


def add_number(numbers: List[int]) -> List[int]:
    """Возвращает новый список с добавленным элементом (не мутирует исходный)."""
    result = numbers.copy()
    result.append(10)
    return result


def demo_functions() -> None:
    """Функции: def, return, аргументы, область видимости."""
    print("\n=== 4. ФУНКЦИИ ===\n")

    # Базовая функция
    print("is_adult:")
    print(f"  is_adult(20) = {is_adult(20)}")
    print(f"  is_adult(15) = {is_adult(15)}")

    # Функция, не мутирующая исходный список
    print("\nadd_number (возвращает копию):")
    numbers = [1, 2, 3]
    new_numbers = add_number(numbers)
    print(f"  numbers      = {numbers}      # не изменился")
    print(f"  new_numbers  = {new_numbers}  # новый список")

    # Аргументы по умолчанию
    def greet(name: str, greeting: str = "Привет") -> str:
        return f"{greeting}, {name}!"

    print("\nАргументы по умолчанию:")
    print(f"  greet('Андрей')             = {greet('Андрей')}")
    print(f"  greet('Иван', 'Здравствуй') = {greet('Иван', 'Здравствуй')}")

    # *args / **kwargs
    def sum_all(*args: int) -> int:
        return sum(args)

    print("\n*args:")
    print(f"  sum_all(1, 2, 3)    = {sum_all(1, 2, 3)}")
    print(f"  sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")

    # Лямбда
    print("\nLambda:")
    square = lambda x: x ** 2
    print(f"  square = lambda x: x**2")
    print(f"  square(5) = {square(5)}")
    print(f"  sorted([3,1,2], key=lambda x: -x) = {sorted([3, 1, 2], key=lambda x: -x)}")


# ═══════════════════════════════════════════════════════════════════════════
# 5. КЛАССЫ И НАСЛЕДОВАНИЕ
# ═══════════════════════════════════════════════════════════════════════════

class Person:
    """Базовый класс человека."""

    def __init__(self, name: str):
        self.name = name

    def say_hello(self) -> None:
        print(f"  Привет, я {self.name}")


class Animal:
    """Базовый класс животного."""

    def say(self) -> None:
        print("  Какой-то звук")


class Dog(Animal):
    """Собака — наследник Animal."""

    def say(self) -> None:
        print("  Гав!")


class Cat(Animal):
    """Кошка — наследник Animal."""

    def say(self) -> None:
        print("  Мяу!")


def demo_classes() -> None:
    """Классы: __init__, методы, наследование, полиморфизм."""
    print("\n=== 5. КЛАССЫ И НАСЛЕДОВАНИЕ ===\n")

    # Создание объектов
    person1 = Person("Андрей")
    person2 = Person("Иван")
    print("Person:")
    person1.say_hello()
    person2.say_hello()

    # Наследование и полиморфизм
    print("\nНаследование (Animal -> Dog, Cat):")
    dog = Dog()
    cat = Cat()
    dog.say()
    cat.say()

    # isinstance / issubclass
    print("\nПроверка типов:")
    print(f"  isinstance(dog, Animal) = {isinstance(dog, Animal)}")
    print(f"  isinstance(dog, Dog)    = {isinstance(dog, Dog)}")
    print(f"  issubclass(Cat, Animal) = {issubclass(Cat, Animal)}")
    print(f"  issubclass(Dog, Cat)    = {issubclass(Dog, Cat)}")

    # Атрибуты класса vs атрибуты экземпляра
    print("\nАтрибуты класса vs экземпляра:")
    print(f"  Dog — наследует say() от Animal, но переопределяет")
    print(f"  dog.name не задан в __init__, но можно добавить:")
    dog.name = "Шарик"
    print(f"  dog.name = {dog.name}")


# ═══════════════════════════════════════════════════════════════════════════
# 6. ИЗМЕНЯЕМЫЕ СВОЙСТВА КЛАССОВ — ЛОВУШКА
# ═══════════════════════════════════════════════════════════════════════════

class Hello:
    """Класс с изменяемым атрибутом на уровне класса — ЛОВУШКА!"""
    test: Dict[str, int] = {"a": 0}

    def __init__(self, upd: Dict[str, int]) -> None:
        self.test.update(upd)


class Hello1:
    """Правильный вариант: атрибут создаётся в __init__ для каждого экземпляра."""
    test: Dict[str, int] | None = None

    def __init__(self, upd: Dict[str, int]) -> None:
        self.test = {"a": 0}
        self.test.update(upd)


def demo_mutable_class_attrs() -> None:
    """Изменяемые атрибуты класса — общий словарь для всех экземпляров."""
    print("\n=== 6. ИЗМЕНЯЕМЫЕ СВОЙСТВА КЛАССОВ ===\n")

    print("--- ЛОВУШКА: class-level изменяемый атрибут ---\n")

    x = Hello({"b": 1})
    print(f"  x = Hello({{'b': 1}})")
    print(f"  x.test = {x.test}")

    y = Hello({"c": 2})
    print(f"  y = Hello({{'c': 2}})")
    print(f"  x.test = {x.test}   # x тоже изменился!")
    print(f"  y.test = {y.test}")
    print(f"  x.test is y.test: {x.test is y.test}  # один объект на двоих")

    print("\n--- ПРАВИЛЬНО: атрибут в __init__ ---\n")

    x = Hello1({"b": 1})
    print(f"  x = Hello1({{'b': 1}})")
    print(f"  x.test = {x.test}")

    y = Hello1({"c": 2})
    print(f"  y = Hello1({{'c': 2}})")
    print(f"  x.test = {x.test}   # x не изменился")
    print(f"  y.test = {y.test}")
    print(f"  x.test is y.test: {x.test is y.test}  # разные объекты")

    print("\n  Вывод: никогда не кладите изменяемые объекты (list, dict, set)")
    print("  в атрибуты класса. Создавайте их в __init__.")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_type_hints()
    demo_strings()
    demo_mutable_id()
    demo_functions()
    demo_classes()
    demo_mutable_class_attrs()


if __name__ == "__main__":
    main()

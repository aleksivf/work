"""Семинар: Словари (dict) и dict comprehensions.

По материалам Лекции 2 (Основы программирования на Python, НИЯУ МИФИ).

Структура:
  1. Создание и доступ к элементам
  2. Добавление, обновление и удаление
  3. Проверка ключей, keys(), values(), items()
  4. Итерация по словарю
  5. Dict comprehension
  6. Практика: частота слов в тексте
  7. Практика: словарь как таблица поиска
"""

from __future__ import annotations

from collections import Counter


# ═══════════════════════════════════════════════════════════════════════════
# 1. СОЗДАНИЕ И ДОСТУП К ЭЛЕМЕНТАМ
# ═══════════════════════════════════════════════════════════════════════════

def demo_create_access() -> None:
    """Создание словаря и доступ к значениям."""
    print("=== 1. СОЗДАНИЕ И ДОСТУП ===\n")

    person = {"name": "Alice", "age": 20}
    print(f"person = {person}")

    # Доступ по ключу — KeyError если ключа нет
    print(f"\nperson['name'] = {person['name']!r}")

    # get — безопасный доступ (возвращает None вместо KeyError)
    print(f"person.get('name') = {person.get('name')!r}")
    print(f"person.get('city') = {person.get('city')}")              # None
    print(f"person.get('city', 'Unknown') = {person.get('city', 'Unknown')!r}")

    # len
    print(f"\nlen(person) = {len(person)}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. ДОБАВЛЕНИЕ, ОБНОВЛЕНИЕ И УДАЛЕНИЕ
# ═══════════════════════════════════════════════════════════════════════════

def demo_add_update_delete() -> None:
    """Добавление, обновление и удаление пар ключ-значение."""
    print("\n=== 2. ДОБАВЛЕНИЕ, ОБНОВЛЕНИЕ, УДАЛЕНИЕ ===\n")

    person = {"name": "Alice", "age": 20}
    print(f"исходный: {person}")

    # Добавление нового ключа
    person["city"] = "Moscow"
    print(f"после person['city'] = 'Moscow': {person}")

    # Обновление существующего
    person["age"] = 21
    print(f"после person['age'] = 21: {person}")

    # Удаление через del
    del person["city"]
    print(f"после del person['city']: {person}")

    # pop — удаляет и возвращает значение
    age = person.pop("age")
    print(f"person.pop('age') = {age}")
    print(f"после pop: {person}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. ПРОВЕРКА КЛЮЧЕЙ, KEYS(), VALUES(), ITEMS()
# ═══════════════════════════════════════════════════════════════════════════

def demo_keys_values_items() -> None:
    """Проверка наличия ключа, методы keys(), values(), items()."""
    print("\n=== 3. KEYS, VALUES, ITEMS ===\n")

    person = {"name": "Alice", "age": 21, "city": "Moscow"}

    # Проверка наличия ключа
    print(f"'name' in person: {'name' in person}")     # True
    print(f"'email' in person: {'email' in person}")   # False

    # keys, values, items — возвращают view-объекты
    print(f"\nperson.keys()  = {person.keys()}")
    print(f"person.values() = {person.values()}")
    print(f"person.items()  = {person.items()}")

    # Преобразование в список
    print(f"\nlist(person.keys())  = {list(person.keys())}")
    print(f"list(person.values()) = {list(person.values())}")
    print(f"list(person.items())  = {list(person.items())}")


# ═══════════════════════════════════════════════════════════════════════════
# 4. ИТЕРАЦИЯ ПО СЛОВАРЮ
# ═══════════════════════════════════════════════════════════════════════════

def demo_iteration() -> None:
    """Способы итерации по словарю."""
    print("\n=== 4. ИТЕРАЦИЯ ===\n")

    person = {"name": "Alice", "age": 21, "city": "Moscow"}

    # Итерация по ключам (по умолчанию)
    print("for key in person:")
    for key in person:
        print(f"  {key}")

    # Итерация по ключам и значениям
    print("\nfor key, value in person.items():")
    for key, value in person.items():
        print(f"  {key}: {value}")


# ═══════════════════════════════════════════════════════════════════════════
# 5. DICT COMPREHENSION
# ═══════════════════════════════════════════════════════════════════════════

def demo_dict_comprehension() -> None:
    """Генераторы словарей (dict comprehension)."""
    print("\n=== 5. DICT COMPREHENSION ===\n")

    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # Квадраты всех чисел
    squares = {x: x ** 2 for x in numbers}
    print(f"{{x: x**2 for x in numbers}} = {squares}")

    # С условием — только чётные
    even_squares = {x: x ** 2 for x in numbers if x % 2 == 0}
    print(f"{{x: x**2 for x in numbers if x % 2 == 0}} = {even_squares}")

    # Переворот словаря (ключи и значения меняются местами)
    reversed_dict = {v: k for k, v in squares.items()}
    print(f"переворот squares = {reversed_dict}")


# ═══════════════════════════════════════════════════════════════════════════
# 6. ПРАКТИКА: ЧАСТОТА СЛОВ В ТЕКСТЕ
# ═══════════════════════════════════════════════════════════════════════════

def demo_word_frequency() -> None:
    """Подсчёт частоты слов в тексте с помощью словаря."""
    print("\n=== 6. ЧАСТОТА СЛОВ ===\n")

    text = "the cat sat on the mat the cat ran"
    print(f"текст: {text!r}")

    words = text.split()
    frequency: dict[str, int] = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1

    print("\nчастота слов:")
    for word, count in sorted(frequency.items()):
        print(f"  {word}: {count}")

    # То же самое через Counter
    counter = Counter(words)
    print(f"\nCounter(text.split()) = {dict(counter)}")
    print(f"3 самых частых: {counter.most_common(3)}")


# ═══════════════════════════════════════════════════════════════════════════
# 7. ПРАКТИКА: СЛОВАРЬ КАК ТАБЛИЦА ПОИСКА
# ═══════════════════════════════════════════════════════════════════════════

def demo_lookup_table() -> None:
    """Словарь как таблица поиска (lookup table)."""
    print("\n=== 7. ТАБЛИЦА ПОИСКА ===\n")

    digits_to_words = {
        0: "ноль", 1: "один", 2: "два", 3: "три", 4: "четыре",
        5: "пять", 6: "шесть", 7: "семь", 8: "восемь", 9: "девять",
    }

    number = 7
    print(f"цифра {number} -> {digits_to_words.get(number, 'неизвестно')}")

    number = 15
    print(f"цифра {number} -> {digits_to_words.get(number, 'неизвестно')}")

    # Перевод числа в слова посимвольно
    phone = 38021
    print(f"\nтелефон {phone}:")
    result = " ".join(digits_to_words[int(d)] for d in str(phone))
    print(f"  {result}")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_create_access()
    demo_add_update_delete()
    demo_keys_values_items()
    demo_iteration()
    demo_dict_comprehension()
    demo_word_frequency()
    demo_lookup_table()


if __name__ == "__main__":
    main()

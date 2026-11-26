"""Семинар: Обработка исключений.

По материалам Лекции 4 (Основы программирования на Python, НИЯУ МИФИ).

Темы:
  - try / except / else / finally
  - перехват конкретных типов исключений
  - raise: генерация, перевызов, цепочка причин (from)
  - собственные исключения и иерархия
"""

from __future__ import annotations


# ═══════════════════════════════════════════════════════════════════════════
# 1. TRY / EXCEPT / ELSE / FINALLY
# ═══════════════════════════════════════════════════════════════════════════

def demo_try_except() -> None:
    """Базовый try/except с разными типами исключений."""
    print("=== 2.1 TRY / EXCEPT ===\n")

    for user_input in ["10", "hello", "0"]:
        try:
            number = int(user_input)
            result = 100 / number
        except Exception as esdaf:
            #print(f"  '{user_input}' -> Некорректное число. {esdaf}")
            if type(esdaf) == ValueError:
                print("value:", esdaf)
            elif type(esdaf) == ZeroDivisionError:
                print("zero:", esdaf)

# ═══════════════════════════════════════════════════════════════════════════
# 2. RAISE — ГЕНЕРАЦИЯ И ПЕРЕВЫЗОВ
# ═══════════════════════════════════════════════════════════════════════════

def demo_raise() -> None:
    """Генерация и перевызов исключений."""
    print("\n=== 2.2 RAISE ===\n")

    def set_age(age: int) -> None:
        if age < 0:
            raise ValueError("Возраст не может быть отрицательным")
        print(f"  Возраст установлен: {age}")

    try:
        set_age(-5)
    except ValueError as e:
        print(f"  Поймано: {e}")

    # Перевызов (re-raise)
    try:
        try:
            x = 10 / 0
        except ZeroDivisionError:
            print("  Логируем ошибку...")
            raise
    except ZeroDivisionError:
        print("  Перевызвано то же исключение")

    # raise ... from ... — цепочка причин
    try:
        try:
            open("несуществующий_файл_12345.txt")
        except FileNotFoundError as exc:
            raise RuntimeError("Не удалось запустить приложение") from exc
    except RuntimeError as e:
        print(f"  {type(e).__name__}: {e}")
        print(f"  Причина: {type(e.__cause__).__name__}")


# ═══════════════════════════════════════════════════════════════════════════
# 3. СОБСТВЕННЫЕ ИСКЛЮЧЕНИЯ
# ═══════════════════════════════════════════════════════════════════════════

class ApplicationError(Exception):
    """Базовое исключение приложения."""


class ValidationError(ApplicationError):
    """Ошибка валидации данных."""


class AuthenticationError(ApplicationError):
    """Ошибка аутентификации."""


def demo_custom_exceptions() -> None:
    """Собственные исключения с иерархией."""
    print("\n=== 2.3 СОБСТВЕННЫЕ ИСКЛЮЧЕНИЯ ===\n")

    def login(password: str) -> None:
        if len(password) < 8:
            raise ValidationError("Пароль слишком короткий")
        if password != "secret123":
            raise AuthenticationError("Неверный пароль")
        print("  Вход выполнен")

    for pwd in ["abc", "wrongpass", "secret123"]:
        try:
            login(pwd)
        except ValidationError as e:
            print(f"  '{pwd}' -> ValidationError: {e}")
        except AuthenticationError as e:
            print(f"  '{pwd}' -> AuthenticationError: {e}")
        except ApplicationError as e:
            print(f"  '{pwd}' -> ApplicationError: {e}")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_try_except()
    demo_raise()
    demo_custom_exceptions()


if __name__ == "__main__":
    main()

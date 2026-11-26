"""Семинар: Стандартная библиотека и контекстные менеджеры.

По материалам Лекции 4 (Основы программирования на Python, НИЯУ МИФИ).

Темы:
  - pathlib — пути, навигация, поиск, быстрые методы чтения/записи
  - datetime — дата/время, форматирование, арифметика, компоненты
  - re — регулярные выражения (метасимволы, квантификаторы, классы)
  - контекстные менеджеры — __enter__/__exit__, @contextmanager
"""

from __future__ import annotations

import re
import time
from contextlib import contextmanager
from datetime import date, datetime, timedelta
from pathlib import Path


# ═══════════════════════════════════════════════════════════════════════════
# 1. PATHLIB
# ═══════════════════════════════════════════════════════════════════════════

def demo_pathlib() -> None:
    """Модуль pathlib — работа с путями."""
    print("=== 3.1 PATHLIB ===\n")

    # Создание путей
    p = Path("folder") / "subfolder" / "report.pdf"
    print(f"  Path: {p}")
    print(f"  name: {p.name}")          # report.pdf
    print(f"  stem: {p.stem}")          # report
    print(f"  suffix: {p.suffix}")      # .pdf
    print(f"  parent: {p.parent}")      # folder/subfolder

    # Текущая и домашняя директории
    print(f"  cwd: {Path.cwd()}")
    print(f"  home: {Path.home()}")

    # Проверка свойств
    print(f"  cwd exists: {Path.cwd().exists()}")
    print(f"  cwd is_dir: {Path.cwd().is_dir()}")

    # Быстрые методы чтения/записи
    tmp = Path("pathlib_demo.txt")
    tmp.write_text("Содержимое файла", encoding="utf-8")
    print(f"  read_text: {tmp.read_text(encoding='utf-8')!r}")
    tmp.unlink()

    # glob — поиск по маске
    py_files = list(Path(".").glob("*.py"))
    print(f"  *.py в текущей папке: {[f.name for f in py_files]}")


# ═══════════════════════════════════════════════════════════════════════════
# 2. DATETIME
# ═══════════════════════════════════════════════════════════════════════════

def demo_datetime() -> None:
    """Модуль datetime — дата и время."""
    print("\n=== 3.2 DATETIME ===\n")

    now = datetime.now()
    today = date.today()
    print(f"  now: {now}")
    print(f"  today: {today}")

    # Создание конкретной даты
    d = date(2026, 9, 23)
    print(f"  date(2026, 9, 23): {d}")

    # Форматирование -> строка
    print(f"  strftime: {now.strftime('%d-%m-%Y %H:%M:%S')}")
    print(f"  ISO: {now.isoformat()}")

    # Парсинг строки -> дата
    parsed = datetime.strptime("23-09-2026 14:30", "%d-%m-%Y %H:%M")
    print(f"  strptime: {parsed}")

    # Арифметика дат (timedelta)
    future = now + timedelta(days=10)
    past = now - timedelta(hours=2)
    print(f"  +10 дней: {future}")
    print(f"  -2 часа: {past}")

    diff = future - now
    print(f"  разница: {diff} (тип {type(diff).__name__})")

    # Извлечение компонентов
    print(f"  year={now.year}, month={now.month}, day={now.day}")
    print(f"  weekday: {now.weekday()} (0=пн)")
    print(f"  isoweekday: {now.isoweekday()} (1=пн)")


# ═══════════════════════════════════════════════════════════════════════════
# 3. РЕГУЛЯРНЫЕ ВЫРАЖЕНИЯ
# ═══════════════════════════════════════════════════════════════════════════

def demo_regex() -> None:
    """Модуль re — регулярные выражения."""
    print("\n=== 3.3 РЕГУЛЯРНЫЕ ВЫРАЖЕНИЯ ===\n")

    text = "В 2026 году Python исполнилось 35 лет."

    # findall — все совпадения
    numbers = re.findall(r"\d+", text)
    print(f"  findall(\\d+): {numbers}")        # ['2026', '35']

    # search — первое совпадение
    match = re.search(r"(\d+) .*? (\d+)", text)
    if match:
        print(f"  search groups: {match.groups()}")

    # Метасимволы
    print(f"  ^Python: {re.findall(r'^Python', text)}")   # [] — не в начале
    print(f"  лет.$: {re.findall(r'лет\\.$', text)}")     # ['лет.']

    # Квантификаторы
    print(f"  a+: {re.findall(r'a+', 'a aa aaa aaaa')}")
    print(f"  a?: {re.findall(r'colou?r', 'color colour color colr')}")
    print(f"  a*b: {re.findall(r'a*b', 'b ab aab aaab')}")

    # Классы символов
    print(f"  [a-z]+: {re.findall(r'[a-z]+', 'Hello World 123')}")
    print(f"  [a-zA-Z]+: {re.findall(r'[a-zA-Z]+', 'Hello World 123')}")

    # sub — замена
    replaced = re.sub(r"\d+", "X", text)
    print(f"  sub(\\d+->X): {replaced}")

    # split — разбиение
    print(f"  split: {re.split(r'[,;\\s]+', 'a, b; c d')}")

    # Практический пример: извлечение email
    emails_text = "Контакты: alice@mail.ru, bob@gmail.com, test"
    emails = re.findall(r"[\w.]+@[\w.]+", emails_text)
    print(f"  emails: {emails}")


# ═══════════════════════════════════════════════════════════════════════════
# 4. КОНТЕКСТНЫЕ МЕНЕДЖЕРЫ
# ═══════════════════════════════════════════════════════════════════════════

class Timer:
    """Контекстный менеджер через __enter__ / __exit__."""

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.elapsed = time.perf_counter() - self.start
        return False


@contextmanager
def timer_decorator():
    """Контекстный менеджер через @contextmanager."""
    start = time.perf_counter()
    try:
        yield
    finally:
        elapsed = time.perf_counter() - start
        print(f"  @contextmanager: {elapsed:.6f} с")


def demo_context_managers() -> None:
    """Контекстные менеджеры — класс и декоратор."""
    print("\n=== 4. КОНТЕКСТНЫЕ МЕНЕДЖЕРЫ ===\n")

    # Через класс
    with Timer() as t:
        total = sum(range(100_000))
    print(f"  Timer (класс): {t.elapsed:.6f} с, sum={total}")

    # Через @contextmanager
    with timer_decorator():
        sum(range(100_000))

    # Контекстный менеджер + исключение: __exit__ всё равно вызывается
    print("\n  Тест с исключением:")
    try:
        with Timer() as t:
            raise ValueError("Тестовая ошибка")
    except ValueError:
        print(f"  __exit__ вызван, elapsed={t.elapsed:.6f} с, исключение перехвачено")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_pathlib()
    demo_datetime()
    demo_regex()
    demo_context_managers()


if __name__ == "__main__":
    main()

"""Семинар: Работа с файлами.

По материалам Лекции 4 (Основы программирования на Python, НИЯУ МИФИ).

Темы:
  - open, режимы (r, w, a, rb, wb)
  - чтение: read, readline, readlines, построчная итерация
  - запись и дозапись
  - текстовые форматы: CSV, JSON
  - файлоподобные объекты: StringIO, BytesIO
"""

from __future__ import annotations

import csv
import json
from io import BytesIO, StringIO
from pathlib import Path


# ═══════════════════════════════════════════════════════════════════════════
# 1. БАЗОВЫЕ ОПЕРАЦИИ С ФАЙЛАМИ
# ═══════════════════════════════════════════════════════════════════════════

def demo_file_basics() -> None:
    """Базовое чтение и запись текстовых файлов."""
    print("=== 1.1 БАЗОВЫЕ ОПЕРАЦИИ С ФАЙЛАМИ ===\n")

    path = Path("data_demo.txt")

    # Запись (режим "w" — перезапись, "a" — дополнение)
    with open(path, "w", encoding="utf-8") as f:
        f.write("Первая строка\n")
        f.write("Вторая строка\n")
        f.writelines(["Третья\n", "Четвёртая\n"])

    # Чтение всего файла сразу
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    print(f"read():\n{text}")

    # Построчное чтение
    with open(path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            print(f"  строка {i}: {line.rstrip()}")

    # readline / readlines
    with open(path, "r", encoding="utf-8") as f:
        first = f.readline()
        rest = f.readlines()
    print(f"\nreadline(): {first.rstrip()}")
    print(f"readlines(): {[ln.rstrip() for ln in rest]}")

    # Дозапись (режим "a")
    with open(path, "a", encoding="utf-8") as f:
        f.write("Пятая строка (добавлена)\n")

    with open(path, "r", encoding="utf-8") as f:
        print(f"\nПосле дозаписи: {f.read().count(chr(10))} строк")

    path.unlink()


# ═══════════════════════════════════════════════════════════════════════════
# 2. БИНАРНЫЕ ФАЙЛЫ
# ═══════════════════════════════════════════════════════════════════════════

def demo_binary_files() -> None:
    """Бинарные файлы — режимы 'rb' / 'wb'."""
    print("\n=== 1.2 БИНАРНЫЕ ФАЙЛЫ ===\n")

    path = Path("binary_demo.bin")
    data = b"\xd0\x9f\xd1\x80\xd0\xb8\xd0\xb2\xd0\xb5\xd1\x82"  # "Привет" в UTF-8

    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        raw = f.read(4)   # читаем первые 4 байта
        print(f"Первые 4 байта: {raw}")
        rest = f.read()   # читаем остаток
        print(f"Остаток: {rest}")
        print(f"Декодировано: {(raw + rest).decode('utf-8')}")

    path.unlink()


# ═══════════════════════════════════════════════════════════════════════════
# 3. CSV
# ═══════════════════════════════════════════════════════════════════════════

def demo_csv() -> None:
    """Чтение и запись CSV."""
    print("\n=== 1.3 CSV ===\n")

    path = Path("students.csv")
    path.write_text(
        "name,age,score\nAlice,20,91\nBob,21,87\nCharlie,19,95\n",
        encoding="utf-8",
    )

    # Чтение через DictReader
    with open(path, encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            print(f"  {row['name']}: возраст {row['age']}, оценка {row['score']}")

    # Запись через DictWriter
    out_path = Path("students_out.csv")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "age", "score"])
        writer.writeheader()
        writer.writerow({"name": "Diana", "age": 22, "score": 88})
        writer.writerow({"name": "Eve", "age": 20, "score": 99})

    print(f"  Записано в {out_path.name}:")
    print(f"  {out_path.read_text(encoding='utf-8').strip()}")

    path.unlink()
    out_path.unlink()


# ═══════════════════════════════════════════════════════════════════════════
# 4. JSON
# ═══════════════════════════════════════════════════════════════════════════

def demo_json() -> None:
    """Чтение и запись JSON."""
    print("\n=== 1.4 JSON ===\n")

    path = Path("student.json")
    student = {"name": "Alice", "age": 20, "skills": ["Python", "SQL"]}

    # Запись
    with open(path, "w", encoding="utf-8") as f:
        json.dump(student, f, ensure_ascii=False, indent=4)

    # Чтение
    with open(path, encoding="utf-8") as f:
        loaded = json.load(f)

    print(f"  Загружено: {loaded}")
    print(f"  Имя: {loaded['name']}, навыки: {loaded['skills']}")

    path.unlink()


# ═══════════════════════════════════════════════════════════════════════════
# 5. STRINGIO / BYTESIO
# ═══════════════════════════════════════════════════════════════════════════

def demo_stringio_bytesio() -> None:
    """StringIO и BytesIO — файлоподобные объекты в памяти."""
    print("\n=== 1.5 STRINGIO / BYTESIO ===\n")

    # StringIO — текстовый поток в памяти
    stream = StringIO()
    stream.write("Hello\n")
    stream.write("Python")
    stream.seek(0)
    print(f"  StringIO read: {stream.read()!r}")

    # BytesIO — бинарный поток в памяти
    bstream = BytesIO()
    bstream.write(b"Hello")
    bstream.seek(0)
    print(f"  BytesIO read: {bstream.read()!r}")

    # Универсальность: одна функция работает и с файлом, и со строкой
    def count_lines(file_obj):
        return sum(1 for _ in file_obj)

    print(f"  count_lines(StringIO): {count_lines(StringIO('a\nb\nc'))}")
    print(f"  count_lines(open): {count_lines(StringIO('x\ny'))}")


# ═══════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════

def main() -> None:
    demo_file_basics()
    demo_binary_files()
    demo_csv()
    demo_json()
    demo_stringio_bytesio()


if __name__ == "__main__":
    main()

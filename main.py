"""Меню лабораторной работы № 10."""

from functools import partial
from pathlib import Path

from practice_1 import filter_errors
from practice_2 import analyze_numbers
from shopping import analyze_purchases
from log_analysis import analyze_log
from independent_1 import run as notes
from independent_2 import run as random_numbers
from independent_3 import average_grades
from independent_4 import save_errors
from independent_5 import count_levels
from independent_6 import run as todo
from independent_7 import run as safe_read

BASE = Path(__file__).parent
DATA = BASE / "data"
OUTPUT = BASE / "output"

TASKS = {
    "1": ("Практика 1. Фильтрация строк",
          partial(filter_errors, DATA / "app.log")),
    "2": ("Практика 2. Статистика чисел",
          lambda: print(analyze_numbers(DATA / "numbers.txt"))),
    "3": ("Практика 3. Вариант 3: покупки",
          partial(analyze_purchases, DATA / "purchases.txt")),
    "4": ("Комплексная задача: анализ логов",
          partial(analyze_log, DATA / "app.log", OUTPUT / "report.txt")),
    "5": ("СР 1. Заметки", notes),
    "6": ("СР 2. Случайные числа", random_numbers),
    "7": ("СР 3. Средние оценки",
          partial(average_grades, DATA / "grades.csv")),
    "8": ("СР 4. Сохранение ERROR",
          partial(save_errors, DATA / "app.log", OUTPUT / "errors.log")),
    "9": ("СР 5. Анализ уровней логов",
          partial(count_levels, DATA / "app.log", OUTPUT / "sr5" / "report.txt")),
    "10": ("СР 6. Менеджер задач", todo),
    "11": ("СР 7. Безопасное чтение файла", safe_read),
}


def main() -> None:
    while True:
        print("\nЛАБОРАТОРНАЯ РАБОТА № 10")
        for key, (title, _) in TASKS.items():
            print(f"{key}. {title}")
        print("0. Выход")
        choice = input("Выберите пункт: ").strip()
        if choice == "0":
            break
        if choice not in TASKS:
            print("Неверный пункт меню.")
            continue
        _, task = TASKS[choice]
        task()


if __name__ == "__main__":
    main()

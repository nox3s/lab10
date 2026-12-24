import csv
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).parent


def average_grades(filename: Path) -> None:
    grades = defaultdict(list)

    try:
        with filename.open("r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            required = {"ФИО", "Предмет", "Оценка"}
            if not required.issubset(reader.fieldnames or []):
                print("Неверные заголовки CSV.")
                return

            for number, row in enumerate(reader, 2):
                try:
                    name = (row["ФИО"] or "").strip()
                    subject = (row["Предмет"] or "").strip()
                    grade = int(row["Оценка"] or "")
                    if not name or not subject or not 1 <= grade <= 5:
                        raise ValueError
                    grades[name].append(grade)
                except ValueError:
                    print(f"Строка {number}: пропущена неверная оценка.")

        for name, marks in sorted(grades.items()):
            print(f"{name}: {sum(marks) / len(marks):.2f}")
        if not grades:
            print("Нет корректных оценок.")
    except FileNotFoundError:
        print("Файл оценок не найден!")
    except (OSError, UnicodeError, csv.Error) as error:
        print(f"Ошибка чтения CSV: {error}")


if __name__ == "__main__":
    average_grades(BASE / "data" / "grades.csv")

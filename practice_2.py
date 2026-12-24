from math import isfinite
from pathlib import Path


def analyze_numbers(filename: str) -> dict:
    numbers = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                try:
                    num = float(line.strip())
                    if not isfinite(num):
                        raise ValueError
                    numbers.append(num)
                except ValueError:
                    print(f"Пропущено некорректное значение: {line.strip()}")
    except FileNotFoundError:
        return {"error": "Файл не найден"}
    except (OSError, UnicodeError) as error:
        return {"error": f"Ошибка чтения: {error}"}

    if not numbers:
        return {"error": "Нет корректных чисел"}

    return {
        "sum": sum(numbers),
        "average": sum(numbers) / len(numbers),
        "max": max(numbers),
        "min": min(numbers),
    }


if __name__ == "__main__":
    print(analyze_numbers(Path(__file__).parent / "data" / "numbers.txt"))

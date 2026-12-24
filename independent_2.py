import random
from pathlib import Path

BASE = Path(__file__).parent


def generate_numbers(filename: Path, seed=None) -> None:
    filename.parent.mkdir(parents=True, exist_ok=True)
    generator = random.Random(seed)
    with filename.open("w", encoding="utf-8") as file:
        for _ in range(10):
            file.write(f"{generator.randint(1, 100)}\n")


def save_statistics(filename: Path, result_path: Path) -> None:
    with filename.open("r", encoding="utf-8") as file:
        numbers = [int(line.strip()) for line in file]
    if not numbers:
        print("Файл чисел пуст.")
        return

    result = f"Сумма: {sum(numbers)}\n"
    result += f"Среднее: {sum(numbers) / len(numbers):.2f}\n"
    with result_path.open("w", encoding="utf-8") as file:
        file.write(result)
    print("Числа:", ", ".join(map(str, numbers)))
    print(result, end="")
    print(f"Результат сохранён: {result_path.name}")


def run(seed=None) -> None:
    try:
        generate_numbers(BASE / "output" / "numbers.txt", seed)
        save_statistics(
            BASE / "output" / "numbers.txt",
            BASE / "output" / "result.txt",
        )
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    run()

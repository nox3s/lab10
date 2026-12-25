from pathlib import Path

BASE = Path(__file__).parent


def count_levels(source: Path, destination: Path) -> None:
    levels = {"ERROR": 0, "WARNING": 0, "INFO": 0}
    try:
        with source.open("r", encoding="utf-8") as file:
            for line in file:
                # Уровень записи указан в первых квадратных скобках.
                start = line.find("[")
                end = line.find("]", start + 1)
                if start == -1 or end == -1:
                    continue
                level = line[start + 1:end]
                if level in levels:
                    levels[level] += 1

        lines = [f"{level}: {count}" for level, count in levels.items()]
        destination.parent.mkdir(parents=True, exist_ok=True)
        with destination.open("w", encoding="utf-8") as file:
            file.write("\n".join(lines) + "\n")
        print("\n".join(lines))
        print(f"Отчёт сохранён: {destination.name}")
    except FileNotFoundError:
        print("Не удалось найти файл.")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    count_levels(BASE / "data" / "app.log",
                 BASE / "output" / "sr5" / "report.txt")
from pathlib import Path

BASE = Path(__file__).parent


def save_errors(source: Path, destination: Path) -> None:
    try:
        with source.open("r", encoding="utf-8") as input_file:
            destination.parent.mkdir(parents=True, exist_ok=True)
            count = 0
            with destination.open("w", encoding="utf-8") as output_file:
                for line in input_file:
                    if "ERROR" in line:
                        output_file.write(line)
                        count += 1
        print(f"Сохранено строк с ERROR: {count}")
        print(f"Результат сохранён: {destination.name}")
        print(destination.read_text(encoding="utf-8"), end="")
    except FileNotFoundError:
        print("Файл лога не найден!")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    save_errors(BASE / "data" / "app.log", BASE / "output" / "errors.log")

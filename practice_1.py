from pathlib import Path


def filter_errors(filename: str) -> None:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_num, line in enumerate(file, 1):
                if "ERROR" in line:
                    print(f"Строка {line_num}: {line.strip()}")
    except FileNotFoundError:
        print(f"Файл {filename} не найден!")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка чтения файла: {error}")


if __name__ == "__main__":
    filter_errors(Path(__file__).parent / "data" / "app.log")

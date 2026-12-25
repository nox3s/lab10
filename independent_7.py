import sys


def safe_read(filename: str) -> list[str]:
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return [line.rstrip("\n") for line in file]
    except FileNotFoundError:
        print("Файл не найден. Проверьте имя файла.")
    except PermissionError:
        print("Нет прав на чтение файла.")
    except (OSError, UnicodeError) as error:
        print(f"Не удалось прочитать файл: {error}")
    return []


def run(filename: str | None = None) -> None:
    if filename is None:
        filename = input("Введите имя файла: ").strip()
    for line in safe_read(filename):
        print(line)


if __name__ == "__main__":
    run(sys.argv[1] if len(sys.argv) > 1 else None)
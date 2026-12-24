from pathlib import Path

BASE = Path(__file__).parent
NOTES = BASE / "output" / "notes.txt"


def add_notes(filename: Path) -> None:
    filename.parent.mkdir(parents=True, exist_ok=True)
    with filename.open("a", encoding="utf-8") as file:
        print("Вводите строки (пустая строка — завершение):")
        while True:
            text = input("> ")
            if not text:
                break
            file.write(text + "\n")
    print("Записи сохранены.")


def show_notes(filename: Path) -> None:
    try:
        with filename.open("r", encoding="utf-8") as file:
            print("Все записи:")
            for line in file:
                print(line.rstrip("\n"))
    except FileNotFoundError:
        print("Записей пока нет.")


def run() -> None:
    try:
        add_notes(NOTES)
        show_notes(NOTES)
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    run()

from pathlib import Path

BASE = Path(__file__).parent
TASKS_PATH = BASE / "output" / "tasks.txt"


def load_tasks(path: Path) -> list[str]:
    try:
        with path.open("r", encoding="utf-8") as file:
            return [line.rstrip("\n") for line in file if line.strip()]
    except FileNotFoundError:
        return []


def save_tasks(path: Path, tasks: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        for task in tasks:
            file.write(task + "\n")


def show_tasks(tasks: list[str]) -> None:
    if not tasks:
        print("Список задач пуст.")
    for number, task in enumerate(tasks, start=1):
        print(f"{number}. {task}")


def run(path: Path = TASKS_PATH) -> None:
    try:
        tasks = load_tasks(path)
        while True:
            print("\n1. Показать задачи\n2. Добавить задачу")
            print("3. Отметить выполненной\n0. Выход")
            choice = input("Выберите пункт: ").strip()
            if choice == "0":
                break
            if choice == "1":
                show_tasks(tasks)
            elif choice == "2":
                name = input("Новая задача: ").strip()
                if not name:
                    print("Название не должно быть пустым.")
                    continue
                tasks.append("[ ] " + name)
                save_tasks(path, tasks)
                print("Задача добавлена.")
            elif choice == "3":
                show_tasks(tasks)
                if not tasks:
                    continue
                try:
                    number = int(input("Номер задачи: "))
                    if not 1 <= number <= len(tasks):
                        raise ValueError
                except ValueError:
                    print("Неверный номер задачи.")
                    continue
                task = tasks[number - 1]
                if task.startswith("[X] "):
                    print("Задача уже выполнена.")
                    continue
                tasks[number - 1] = "[X] " + task[4:]
                save_tasks(path, tasks)
                print("Задача выполнена.")
            else:
                print("Неверный пункт меню.")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    run()
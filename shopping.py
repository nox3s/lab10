import re
import sys
from decimal import Decimal
from pathlib import Path


def analyze_purchases(filename: str) -> None:
    total = Decimal("0")
    expensive = []

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for number, line in enumerate(file, 1):
                fields = line.strip().split(";")
                if len(fields) != 2 or not fields[0].strip():
                    print(f"Строка {number}: неверный формат.")
                    continue

                name, price_text = (field.strip() for field in fields)
                if not re.fullmatch(r"[0-9]{1,9}(\.[0-9]{1,2})?", price_text):
                    print(f"Строка {number}: неверный формат.")
                    continue

                price = Decimal(price_text)
                total += price
                if price > 1000:
                    expensive.append((name, price))

    except FileNotFoundError:
        print("Файл покупок не найден!")
        return
    except (OSError, UnicodeError) as error:
        print(f"Ошибка чтения файла: {error}")
        return

    print(f"Общая стоимость: {total:.2f} руб.")
    print("Покупки дороже 1000 рублей:")
    if not expensive:
        print("Нет таких покупок.")
    for name, price in expensive:
        print(f"{name}: {price:.2f} руб.")


if __name__ == "__main__":
    default = Path(__file__).parent / "data" / "purchases.txt"
    analyze_purchases(sys.argv[1] if len(sys.argv) > 1 else default)

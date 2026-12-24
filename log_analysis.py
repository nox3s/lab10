import re
from collections import Counter
from datetime import datetime
from ipaddress import IPv4Address
from pathlib import Path

BASE = Path(__file__).parent

log_pattern = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2}) "
    r"(?P<time>\d{2}:\d{2}:\d{2}) "
    r"\[(?P<level>[A-Z]+)\] "
    r"(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}) - "
    r"(?P<message>.+)"
)


def parse_log_line(line: str) -> dict | None:
    match = log_pattern.fullmatch(line.strip())
    if not match:
        return None
    data = match.groupdict()
    try:
        IPv4Address(data["ip"])
        datetime.fromisoformat(data["date"] + " " + data["time"])
    except ValueError:
        return None
    return data


def analyze_log(filename: Path, report_path: Path) -> None:
    levels = Counter({"ERROR": 0, "WARNING": 0, "INFO": 0})
    error_ips = Counter()
    unique_ips = set()
    skipped = 0

    try:
        with filename.open("r", encoding="utf-8") as file:
            for line in file:
                data = parse_log_line(line)
                if data is None:
                    skipped += 1
                    continue
                levels[data["level"]] += 1
                unique_ips.add(data["ip"])
                if data["level"] == "ERROR":
                    error_ips[data["ip"]] += 1

        lines = [f"Всего записей: {sum(levels.values())}"]
        for level, count in sorted(levels.items()):
            lines.append(f"{level}: {count}")
        lines.append(f"Пропущено строк: {skipped}")
        lines.append(f"Уникальные IP: {len(unique_ips)}")
        for ip in sorted(unique_ips, key=IPv4Address):
            lines.append(ip)
        if error_ips:
            worst_ip = min(
                error_ips, key=lambda ip: (-error_ips[ip], IPv4Address(ip))
            )
            lines.append(
                f"Больше всего ошибок: {worst_ip} ({error_ips[worst_ip]})"
            )
        else:
            lines.append("Ошибок ERROR нет.")

        report_path.parent.mkdir(parents=True, exist_ok=True)
        with report_path.open("w", encoding="utf-8") as file:
            file.write("\n".join(lines) + "\n")

        print("\n".join(lines))
        print(f"Отчёт сохранён: {report_path.name}")
    except FileNotFoundError:
        print("Файл лога не найден!")
    except (OSError, UnicodeError) as error:
        print(f"Ошибка работы с файлом: {error}")


if __name__ == "__main__":
    analyze_log(BASE / "data" / "app.log", BASE / "output" / "report.txt")

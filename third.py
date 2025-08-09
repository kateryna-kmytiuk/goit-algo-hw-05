from pathlib import Path
from collections import defaultdict
import sys


def parse_log_line(line: str):
    """
    Перетворення рядку логів на словник з датою, часом, рівнем, повідомленням.
    """
    parts = line.strip().split(' ', 3)
    dict_line = {
        'date': parts[0],
        'time': parts[1],
        'level': parts[2],
        'log': parts[3]
    }
    return dict_line


def load_logs(file_path: str):
    """
    Читання файлу логів та парсинг кожного рядку.
    """
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        print(f"ПОМИЛКА: Файл '{file_path}' не існує.")
        return []
    try:
        logs = [parse_log_line(line) for line in path.read_text().splitlines()]
        return logs
    except IndexError:
        print("ПОМИЛКА: Неправильна структура файлу.")
        return []


def filter_logs_by_level(logs: list, level: str):
    """
    Фільтрація всіх логів відповідно до заданого рівня.
    """
    return [log for log in logs if log['level'] == level]


def count_logs_by_level(logs: list):
    """
    Підрахунок кількості записів з кожним рівнем логування.
    """
    levels = defaultdict(int)
    for log in logs:
        levels[log['level']] += 1
    return dict(levels)


def display_log_counts(counts: dict):
    """
    Форматування результатів підрахунку записів
    за кожним рівнем логування у вигляді таблиці.
    """
    header_1 = 'Рівень логування '
    header_2 = 'Кількість '
    print(f"{header_1} | {header_2}")
    print(f"{'-' * len(header_1)}-|-{'-' * len(header_2)}")
    for key, value in counts.items():
        print(f"{key:<{len(header_1)}} | {value}")
    return


def main():
    data = sys.argv
    if len(data) < 2:
        print('ПОМИЛКА: Потрібно вказати шлях до log файлу.')
        return
    file = data[1]
    logs = load_logs(file)
    if logs == []:
        return
    display_log_counts(count_logs_by_level(logs))
    print()

    if len(data) > 2:
        level = data[2].upper()
        filtered_logs = filter_logs_by_level(logs, level)
        if len(filtered_logs) > 0:
            print(f"Деталі логів для рівня '{level}':")
            for item in filtered_logs:
                print(f"{item['date']} {item['time']} - {item['log']}")
        else:
            print(f"У файлі відсутній рівень логів '{level}'")


if __name__ == "__main__":
    main()

import argparse

from log_filter import filter_logs_by_time
from log_parser import parse_log_line
from log_reader import read_logs_from_files

parser = argparse.ArgumentParser(
    prog="analyzer",
    description="Анализатор логов NGINX.",
    epilog="Example: analyzer --path logs/*.log --format markdown",
)
parser.add_argument("--path", help="Путь к логам (local or URL).")
parser.add_argument("--from", dest="from_date", help="Начальная дата для фильтрации логов.", default=None)
parser.add_argument("--to", dest="to_date", help="Конечная дата для фильтрации логов.", default=None)
parser.add_argument("--format", help="markdown or adoc")

args = parser.parse_args()
logs = read_logs_from_files(args.path)

print(f"Путь к логам: {args.path}")
print(f"Прочитано {len(logs)} строк из файлов.")
print(logs[0])

# Парсинг логов
parsed_logs = []
for line in logs:
    try:
        parsed_logs.append(parse_log_line(line))
    except ValueError as e:
        print(f"Ошибка парсинга строки: {e}")

print(f"Успешно разобрано {len(parsed_logs)} строк.")
print(args.from_date, args.to_date)
print(args.format)
print(parsed_logs[0])
filtered_logs = filter_logs_by_time(parsed_logs, args.from_date, args.to_date)
print(len(filtered_logs))

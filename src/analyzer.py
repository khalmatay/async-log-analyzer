import argparse

from log_collect_statistics import collect_statistics
from log_filter import filter_logs_by_time, filter_logs_by_field
from log_generate_report import generate_report, save_report_to_file
from log_parser import parse_log_line
from log_reader import read_logs_from_files, read_logs_from_url

parser = argparse.ArgumentParser(
    prog="analyzer",
    description="Анализатор логов NGINX.",
    epilog="Example: analyzer --path logs/*.log --format markdown",
)
parser.add_argument("--path", help="Путь к логам (local or URL).")
parser.add_argument("--from", dest="from_date", help="Начальная дата для фильтрации логов.", default=None)
parser.add_argument("--to", dest="to_date", help="Конечная дата для фильтрации логов.", default=None)
parser.add_argument("--format", help="markdown or adoc", default="markdown")
parser.add_argument("--filter-field", help="Поле для фильтрации (например, method, user_agent).", default=None)
parser.add_argument("--filter-value", help="Значение для фильтрации (например, GET, Mozilla*).", default=None)

args = parser.parse_args()

if args.path.startswith("http://") or args.path.startswith("https://"):
    logs = read_logs_from_url(args.path)
    file_names = [args.path]
else:
    logs, file_names = read_logs_from_files(args.path)

parsed_logs = []
for line in logs:
    try:
        parsed_logs.append(parse_log_line(line))
    except ValueError as e:
        print(f"Ошибка парсинга строки: {e}")

filtered_logs = filter_logs_by_time(parsed_logs, args.from_date, args.to_date)

if args.filter_field and args.filter_value:
    filtered_logs = filter_logs_by_field(filtered_logs, args.filter_field, args.filter_value)

statistics = collect_statistics(filtered_logs,
                                file_names=", ".join(file_names),
                                start_date=args.from_date,
                                end_date=args.to_date,
                                )

report = generate_report(statistics, format=args.format)

save_report_to_file(report, args.format)
print("Ready")

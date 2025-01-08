import argparse

from log_parser import parse_log_line
from log_reader import read_logs_from_files

parser = argparse.ArgumentParser(
    prog="analyzer",
    description="Analyzer tool for  NGINX logs.",
    epilog="Example: analyzer --path logs/*.log --format markdown",
)
parser.add_argument("--path", help="path to logs(local or URL).")

args = parser.parse_args()
logs = read_logs_from_files(args.path)

print(f"Путь к логам: {args.path}")
print(f"Прочитано {len(logs)} строк из файлов.")
print(logs[0:2])
if logs:
    parsed_log = parse_log_line(logs[0])
    print("Разобранная строка:", parsed_log)

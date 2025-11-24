# analyzer.py
import argparse
import asyncio
import logging
import queue
import threading
import time
from typing import List, Dict

from decorators import timed
from exceptions import InvalidLogFormatError, FileReadError
from log_collect_statistics import collect_statistics
from log_filter import filter_logs_by_time, filter_logs_by_field
from log_generate_report import generate_report, save_report_to_file
from log_parser import parse_log_line
from log_reader import read_logs_from_files, read_logs_from_url, stream_logs_from_file_async

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

parser = argparse.ArgumentParser(
    prog="analyzer",
    description="Анализатор логов NGINX.",
    epilog="Example: analyzer --path logs/*.log --format markdown --mode sync",
)
parser.add_argument("--path", help="Путь к логам (local or URL).")
parser.add_argument("--from", dest="from_date", help="Начальная дата для фильтрации логов.", default=None)
parser.add_argument("--to", dest="to_date", help="Конечная дата для фильтрации логов.", default=None)
parser.add_argument("--format", help="markdown or adoc", default="markdown")
parser.add_argument("--filter-field", help="Поле для фильтрации (например, method, user_agent).", default=None)
parser.add_argument("--filter-value", help="Значение для фильтрации (например, GET, Mozilla*).", default=None)
parser.add_argument(
    "--mode",
    choices=["sync", "threads", "async-tail"],
    default="sync",
    help="Режим работы: sync (по умолчанию), threads, async-tail (асинхронный tail одного файла).",
)
parser.add_argument(
    "--interval",
    type=float,
    default=5.0,
    help="Интервал (сек) для вывода статистики в async-tail режиме.",
)

args = parser.parse_args()


# ========= Общие вспомогательные функции =========

def _filter_and_collect(parsed_logs: List[Dict], file_names: List[str]) -> Dict:
    """Общая логика фильтрации и сбора статистики."""
    filtered_logs = filter_logs_by_time(parsed_logs, args.from_date, args.to_date)

    if args.filter_field and args.filter_value:
        filtered_logs = filter_logs_by_field(filtered_logs, args.filter_field, args.filter_value)

    statistics = collect_statistics(
        filtered_logs,
        file_names=", ".join(file_names),
        start_date=args.from_date,
        end_date=args.to_date,
    )
    return statistics


# ========= Синхронный режим =========

@timed
def run_sync() -> None:
    """Полностью синхронный режим (твой исходный вариант)."""
    if args.path.startswith("http://") or args.path.startswith("https://"):
        logs = read_logs_from_url(args.path)
        file_names = [args.path]
    else:
        logs, file_names = read_logs_from_files(args.path)

    parsed_logs: List[Dict] = []
    for line in logs:
        try:
            parsed_logs.append(parse_log_line(line))
        except InvalidLogFormatError as e:
            logger.warning("Ошибка парсинга строки: %s", e)

    statistics = _filter_and_collect(parsed_logs, file_names)
    report = generate_report(statistics, format=args.format)
    save_report_to_file(report, args.format)
    print("Ready (sync)")


# ========= Многопоточный режим =========

@timed
def run_threads() -> None:
    """
    Многопоточная версия:
    - отдельный поток читает файлы построчно и кладет строки в очередь
    - основной поток парсит и копит parsed_logs
    """
    if args.path.startswith("http://") or args.path.startswith("https://"):
        # Для простоты threads-режим только для локальных файлов
        raise FileReadError("threads режим поддерживает только локальные файлы (path без http/https).")

    line_queue: "queue.Queue[str | None]" = queue.Queue(maxsize=1000)
    file_names: List[str] = []

    def reader_thread():
        try:
            import glob
            for file_name in glob.iglob(args.path):
                file_names.append(file_name)
                with open(file_name, "r", encoding="utf-8") as f:
                    for line in f:
                        line_queue.put(line)
        except OSError as e:
            logger.error("Ошибка чтения файла в потоке: %s", e)
        finally:
            line_queue.put(None)  # маркер окончания

    t = threading.Thread(target=reader_thread, daemon=True)
    t.start()

    parsed_logs: List[Dict] = []
    while True:
        line = line_queue.get()
        if line is None:
            break
        try:
            parsed_logs.append(parse_log_line(line))
        except InvalidLogFormatError as e:
            logger.warning("Ошибка парсинга строки: %s", e)

    statistics = _filter_and_collect(parsed_logs, file_names)
    report = generate_report(statistics, format=args.format)
    save_report_to_file(report, args.format)
    print("Ready (threads)")


# ========= Асинхронный режим tail =========

async def run_async_tail() -> None:
    """
    Асинхронный режим: tail одного файла.
    Каждые args.interval секунд выводит краткую статистику по уровням статуса.
    Здесь мы не генерируем отчет в файл, а просто показываем "живую" статистику.
    """
    from collections import Counter

    if args.path.startswith("http://") or args.path.startswith("https://"):
        raise FileReadError("async-tail режим поддерживает только локальный файл.")

    status_counter: Counter = Counter()
    last_print = time.monotonic()

    async for line in stream_logs_from_file_async(args.path):
        try:
            log = parse_log_line(line)
        except InvalidLogFormatError:
            continue

        status = log.get("status", "UNKNOWN")
        status_counter[status] += 1

        now = time.monotonic()
        if now - last_print >= args.interval:
            print(f"[STATS last {args.interval:.0f}s] status_counts = {dict(status_counter)}")
            last_print = now


# ========= Точка входа =========

if __name__ == "__main__":
    try:
        if args.mode == "sync":
            run_sync()
        elif args.mode == "threads":
            run_threads()
        elif args.mode == "async-tail":
            asyncio.run(run_async_tail())
        else:
            raise ValueError(f"Неизвестный режим: {args.mode}")
    except (FileReadError, InvalidLogFormatError, RuntimeError) as e:
        logger.error("ERROR: %s", e)

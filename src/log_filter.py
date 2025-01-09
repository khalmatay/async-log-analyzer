import re
from datetime import datetime, timezone


def filter_logs_by_time(logs, from_date=None, to_date=None):
    if from_date:
        from_date = datetime.fromisoformat(from_date).replace(tzinfo=timezone.utc)
    if to_date:
        to_date = datetime.fromisoformat(to_date).replace(tzinfo=timezone.utc)

    filtered_logs = []
    for log in logs:
        try:
            log_date = datetime.strptime(log['datetime'], '%d/%b/%Y:%H:%M:%S %z')
        except (ValueError, KeyError) as e:
            print(f"Ошибка парсинга даты: {e}")
            continue

        if from_date and log_date < from_date:
            continue
        if to_date and log_date > to_date:
            continue

        filtered_logs.append(log)

    return filtered_logs


def filter_logs_by_field(logs, field, value):
    if not field or not value:
        return logs

    filtered_logs = []
    pattern = re.compile(value)

    for log in logs:
        if field in log and pattern.match(log[field]):
            filtered_logs.append(log)

    return filtered_logs

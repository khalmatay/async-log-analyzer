import re
import statistics
from collections import Counter


def collect_statistics(parsed_logs, file_names=None, start_date=None, end_date=None):
    total_logs = len(parsed_logs)

    resources = Counter(log['resource'] for log in parsed_logs if 'resource' in log)
    most_requested_resources = resources.most_common(5)

    status_codes = Counter(log['status'] for log in parsed_logs if 'status' in log)
    most_common_statuses = status_codes.most_common(5)

    http_methods = Counter(log['method'] for log in parsed_logs if 'method' in log)

    user_agents = Counter(
        re.match(r"^\w+", log['user_agent']).group(0) if 'user_agent' in log and re.match(r"^\w+", log['user_agent']) else "Unknown"
        for log in parsed_logs
    )

    response_sizes = [int(log['size']) for log in parsed_logs if log['size'].isdigit()]
    avg_response_size = round(statistics.mean(response_sizes), 2) if response_sizes else 0
    p95_response_size = round(statistics.quantiles(response_sizes, n=100)[94], 2) if response_sizes else 0

    stats = {
        "file_names": file_names,
        "start_date": start_date,
        "end_date": end_date,
        "total_requests": total_logs,
        "most_requested_resources": most_requested_resources,
        "most_common_statuses": most_common_statuses,
        "http_methods": http_methods,
        "user_agents": user_agents,
        "avg_response_size": avg_response_size,
        "p95_response_size": p95_response_size,
    }

    return stats

HTTP_RESPONSE_STATUS_CODES = {
    "200": "OK",
    "201": "Created",
    "204": "No Content",
    "301": "Moved Permanently",
    "302": "Found",
    "400": "Bad Request",
    "401": "Unauthorized",
    "403": "Forbidden",
    "404": "Not Found",
    "500": "Internal Server Error",
    "502": "Bad Gateway",
    "503": "Service Unavailable",
}


def generate_report(stats, format="markdown"):
    if format == "markdown":
        return generate_markdown_report(stats)
    elif format == "adoc":
        return generate_adoc_report(stats)
    else:
        raise ValueError(f"Unsupported format: {format}")


def generate_markdown_report(stats):
    report = f"""
#### Общая информация

| Метрика                 | Значение       |
|-------------------------|----------------|
| Название файла/файлов   | {stats.get('file_names', 'N/A')} |
| Начальная дата          | {stats.get('start_date', 'N/A')} |
| Конечная дата           | {stats.get('end_date', 'N/A')} |
| Количество запросов     | {stats['total_requests']} |
| Средний размер ответа   | {stats['avg_response_size']}b |
| 95p размера ответа      | {stats.get('p95_response_size', 'N/A')}b |

#### HTTP methods

| Метод     | Количество      |
|-----------|-----------------|
"""
    for method, count in stats["http_methods"].items():
        report += f"| {method} | {count} |\n"

    report += """
#### User Agents

| httpUserAgent         | Количество      |
|-----------------------|-----------------|
"""
    for agent, count in stats["user_agents"].items():
        report += f"| {agent} | {count} |\n"

    report += """
#### Наиболее запрашиваемые ресурсы

| Ресурс         | Количество запросов |
|----------------|---------------------|
"""
    for resource, count in stats["most_requested_resources"]:
        report += f"| {resource} | {count} |\n"

    report += """
#### Наиболее часто встречающиеся коды ответов

| Код  | Имя                  | Количество |
|------|----------------------|------------|
"""
    for status, count in stats["most_common_statuses"]:
        name = HTTP_RESPONSE_STATUS_CODES.get(status, "Unknown")
        report += f"| {status} | {name} | {count} |\n"

    return report


def generate_adoc_report(stats):
    report = f"""
== Общая информация

[cols="1,1", options="header"]
|===
| Метрика | Значение
| Название файла/файлов | {stats.get('file_names', 'N/A')}
| Начальная дата | {stats.get('start_date', 'N/A')}
| Конечная дата | {stats.get('end_date', 'N/A')}
| Количество запросов | {stats['total_requests']}
| Средний размер ответа | {stats['avg_response_size']}b
| 95p размера ответа | {stats.get('p95_response_size', 'N/A')}b
|===

== HTTP methods

[cols="1,1", options="header"]
|===
| Метод | Количество
"""
    for method, count in stats["http_methods"].items():
        report += f"| {method} | {count}\n"

    report += """
|===

== User Agents

[cols="1,1", options="header"]
|===
| httpUserAgent | Количество
"""
    for agent, count in stats["user_agents"].items():
        report += f"| {agent} | {count}\n"

    report += """
|===

== Наиболее запрашиваемые ресурсы

[cols="1,1", options="header"]
|===
| Ресурс | Количество запросов
"""
    for resource, count in stats["most_requested_resources"]:
        report += f"| {resource} | {count}\n"

    report += """
|===

== Наиболее часто встречающиеся коды ответов

[cols="1,1,1", options="header"]
|===
| Код | Имя | Количество
"""
    for status, count in stats["most_common_statuses"]:
        name = HTTP_RESPONSE_STATUS_CODES.get(status, "Unknown")
        report += f"| {status} | {name} | {count}\n"

    report += "|===\n"

    return report


def save_report_to_file(report_content, report_format):
    file_path = "analyzer_output.md" if report_format == "markdown" else "analyzer_output.adoc"
    with open(file_path, 'w', encoding='utf-8') as file:
        file.write(report_content)

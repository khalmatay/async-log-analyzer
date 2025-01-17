from src import generate_markdown_report, generate_adoc_report


def test_markdown_report_format():
    stats = {
        "file_names": "logs/log1.txt, logs/log2.txt",
        "start_date": "2024-11-01",
        "end_date": "2024-11-10",
        "total_requests": 10,
        "avg_response_size": 1200.5,
        "p95_response_size": 2400.75,
        "most_requested_resources": [("/index.html", 5), ("/about.html", 3)],
        "most_common_statuses": [("200", 7), ("404", 3)],
        "http_methods": {"GET": 7, "POST": 3},
        "user_agents": {"Mozilla": 5, "Opera": 2},
    }

    report = generate_markdown_report(stats)

    assert "#### Общая информация" in report

    assert "| Название файла/файлов   | logs/log1.txt, logs/log2.txt |" in report
    assert "| Начальная дата          | 2024-11-01 |" in report
    assert "| Конечная дата           | 2024-11-10 |" in report

    assert "| Код  | Имя                  | Количество |" in report
    assert "| 200 | OK | 7 |" in report


def test_adoc_report_format():
    stats = {
        "file_names": "logs/log1.txt, logs/log2.txt",
        "start_date": "2024-11-01",
        "end_date": "2024-11-10",
        "total_requests": 10,
        "avg_response_size": 1200.5,
        "p95_response_size": 2400.75,
        "most_requested_resources": [("/index.html", 5), ("/about.html", 3)],
        "most_common_statuses": [("200", 7), ("404", 3)],
        "http_methods": {"GET": 7, "POST": 3},
        "user_agents": {"Mozilla": 5, "Opera": 2},
    }

    report = generate_adoc_report(stats)

    assert "== Общая информация" in report

    assert "| Название файла/файлов | logs/log1.txt, logs/log2.txt" in report
    assert "| Начальная дата | 2024-11-01" in report
    assert "| Конечная дата | 2024-11-10" in report

    assert "| Код | Имя | Количество" in report
    assert "| 200 | OK | 7\n" in report

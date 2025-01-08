from src import read_logs_from_files


def test_read_logs_from_files(tmp_path):
    log_file_1 = tmp_path / "test1.txt"
    log_file_2 = tmp_path / "test2.txt"

    log_file_1.write_text(
        '127.0.0.1 - - [08/Jan/2025:00:22:01 +0000] "POST /index.html HTTP/1.1" 200 1024 "-" "Mozilla/5.0"'
    )
    log_file_2.write_text(
        '127.0.0.1 - - [08/Jan/2025:00:22:01 +0000] "GET /index.html HTTP/1.1" 200 1024 "-" "Mozilla/5.0"'
    )

    logs = read_logs_from_files(str(tmp_path / "*.txt"))

    assert len(logs) == 2  # Всего 4 строки в файлах .txt

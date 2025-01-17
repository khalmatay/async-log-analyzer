from src import parse_log_line


def test_parse_log_line_valid():
    log = '127.0.0.1 - - [08/Jan/2025:00:22:01 +0000] "GET /index.html HTTP/1.1" 200 1024 "-" "Mozilla/5.0"'
    parsed = parse_log_line(log)

    assert parsed["ip"] == "127.0.0.1"
    assert parsed["datetime"] == "08/Jan/2025:00:22:01 +0000"
    assert parsed["method"] == "GET"
    assert parsed["resource"] == "/index.html"
    assert parsed["status"] == "200"
    assert parsed["size"] == "1024"
    assert parsed["user_agent"] == "Mozilla/5.0"

from src import collect_statistics


def test_total_requests():
    parsed_logs = [
        {'ip': '127.0.0.1', 'datetime': '08/Jan/2025:00:22:01 +0000', 'method': 'GET', 'resource': '/index.html',
         'status': '200', 'size': '1024', 'user_agent': 'Mozilla/5.0'},
        {'ip': '93.180.71.3', 'datetime': '17/May/2015:08:05:32 +0000', 'method': 'GET',
         'resource': ' / downloads / product_1', 'status': '304', 'size': '0',
         'user_agent': 'Debian APT - HTTP / 1.3(0.8.16~exp12ubuntu10.21)'},
        {'ip': '127.0.0.1', 'datetime': '09/Jan/2025:00:22:01 +0000', 'method': 'GET', 'resource': '/index.html',
         'status': '200', 'size': '1024', 'user_agent': 'Mozilla/5.0'},
    ]
    stats = collect_statistics(parsed_logs)
    assert stats["total_requests"] == 3


def test_most_requested_resources():
    parsed_logs = [
        {"resource": "/index.html", "status": "200", "size": "512"},
        {"resource": "/about.html", "status": "404", "size": "256"},
        {"resource": "/index.html", "status": "200", "size": "1024"},
        {"resource": "/contact.html", "status": "500", "size": "128"},
        {"resource": "/index.html", "status": "200", "size": "768"},
    ]
    stats = collect_statistics(parsed_logs)
    assert stats["most_requested_resources"] == [("/index.html", 3), ("/about.html", 1), ("/contact.html", 1)]


def test_most_common_statuses():
    parsed_logs = [
        {"resource": "/index.html", "status": "200", "size": "512"},
        {"resource": "/about.html", "status": "404", "size": "256"},
        {"resource": "/index.html", "status": "200", "size": "1024"},
        {"resource": "/contact.html", "status": "500", "size": "128"},
        {"resource": "/index.html", "status": "200", "size": "768"},
    ]
    stats = collect_statistics(parsed_logs)
    assert stats["most_common_statuses"] == [("200", 3), ("404", 1), ("500", 1)]


def test_avg_response_size():
    parsed_logs = [
        {"resource": "/index.html", "status": "200", "size": "512"},
        {"resource": "/about.html", "status": "404", "size": "256"},
        {"resource": "/index.html", "status": "200", "size": "1024"},
    ]
    stats = collect_statistics(parsed_logs)
    assert stats["avg_response_size"] == 597.33


def test_empty_logs():
    parsed_logs = []
    stats = collect_statistics(parsed_logs)
    assert stats["total_requests"] == 0
    assert stats["avg_response_size"] == 0
    assert stats["p95_response_size"] == 0
    assert stats["most_requested_resources"] == []
    assert stats["most_common_statuses"] == []


def test_http_methods():
    parsed_logs = [
        {"method": "GET", "resource": "/index.html", "status": "200", "size": "512"},
        {"method": "POST", "resource": "/submit.html", "status": "404", "size": "256"},
        {"method": "GET", "resource": "/index.html", "status": "200", "size": "1024"},
        {"method": "DELETE", "resource": "/delete.html", "status": "500", "size": "128"},
        {"method": "GET", "resource": "/index.html", "status": "200", "size": "768"},
    ]
    stats = collect_statistics(parsed_logs)
    assert stats["http_methods"] == {"GET": 3, "POST": 1, "DELETE": 1}


def test_user_agents_grouped():
    parsed_logs = [
        {"user_agent": "Mozilla/5.0", "method": "GET", "resource": "/index.html", "status": "200", "size": "512"},
        {"user_agent": "Mozilla/5.0 (X11; Linux x86_64)", "method": "POST", "resource": "/submit.html", "status": "404",
         "size": "256"},
        {"user_agent": "Opera/10.0", "method": "GET", "resource": "/index.html", "status": "200", "size": "1024"},
        {"user_agent": "Mozilla/5.0 (Macintosh; U; Intel Mac OS X)", "method": "DELETE", "resource": "/delete.html",
         "status": "500", "size": "128"},
        {"user_agent": "Opera/9.80", "method": "GET", "resource": "/index.html", "status": "200", "size": "768"},
    ]
    stats = collect_statistics(parsed_logs)
    assert stats["user_agents"] == {"Mozilla": 3, "Opera": 2}

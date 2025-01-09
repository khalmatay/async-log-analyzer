import pytest

from src import filter_logs_by_time, filter_logs_by_field


@pytest.fixture
def sample_logs():
    return [
        {"datetime": "17/May/2015:08:05:32 +0000"},
        {"datetime": "17/May/2017:08:05:23 +0000"},
        {"datetime": "17/May/2016:09:05:24 +0000"},
    ]


def test_filter_no_bounds(sample_logs):
    result = filter_logs_by_time(sample_logs)
    assert len(result) == len(sample_logs)


def test_filter_from_date(sample_logs):
    result = filter_logs_by_time(sample_logs, from_date="2015-01-01")
    assert len(result) == 3
    assert result[0]["datetime"] == "17/May/2015:08:05:32 +0000"


def test_filter_to_date(sample_logs):
    result = filter_logs_by_time(sample_logs, to_date="2017-01-01")
    assert len(result) == 2
    assert result[-1]["datetime"] == "17/May/2016:09:05:24 +0000"


def test_filter_between_dates(sample_logs):
    result = filter_logs_by_time(
        sample_logs,
        from_date="2015-01-01",
        to_date="2017-01-01",
    )
    assert len(result) == 2


def test_invalid_date_format():
    invalid_logs = [{"datetime": "invalid_date"}]
    result = filter_logs_by_time(invalid_logs)
    assert len(result) == 0


def test_filter_logs_by_field():
    logs = [
        {"method": "GET", "user_agent": "Mozilla/5.0", "resource": "/index.html"},
        {"method": "POST", "user_agent": "Opera/10.0", "resource": "/submit.html"},
        {"method": "GET", "user_agent": "Mozilla/5.0", "resource": "/about.html"},
    ]

    result = filter_logs_by_field(logs, "method", "GET")
    assert len(result) == 2
    assert result[0]["method"] == "GET"
    assert result[1]["method"] == "GET"

    result = filter_logs_by_field(logs, "user_agent", "Mozilla.*")
    assert len(result) == 2
    assert result[0]["user_agent"] == "Mozilla/5.0"
    assert result[1]["user_agent"] == "Mozilla/5.0"

    result = filter_logs_by_field(logs, "resource", "/index.html")
    assert len(result) == 1
    assert result[0]["resource"] == "/index.html"

import re


def parse_log_line(line):
    pattern = (
        r'(?P<ip>\S+) - - \[(?P<datetime>[^\]]+)\] "(?P<method>\S+) (?P<resource>\S+) \S+" '
        r'(?P<status>\d+) (?P<size>\d+) ".*" "(?P<user_agent>[^"]+)"'
    )
    match = re.match(pattern, line)
    if not match:
        raise ValueError(f"Строка не соответствует формату: {line}")
    return match.groupdict()

import logging
import platform
import os

from log_reader import read_logs_from_file, read_logs_from_url

logging.basicConfig()
logging.getLogger().setLevel(logging.INFO)
logger = logging.getLogger(__name__)


def main() -> None:
    logger.info(platform.python_version())

    file_logs = read_logs_from_file(os.path.expandvars('$HOME/logs.txt'))
    print(f"Прочитано {len(file_logs)} строк из файла.")

    # Пример 2: Чтение с URL
    url_logs = read_logs_from_url(
        'https://raw.githubusercontent.com/elastic/examples/master/Common%20Data%20Formats/nginx_logs/nginx_logs')
    print(f"Прочитано {len(url_logs)} строк с URL.")


if __name__ == "__main__":
    main()

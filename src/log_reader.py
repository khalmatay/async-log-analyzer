import glob
from typing import List, Tuple

import requests


def read_logs_from_files(path) -> Tuple[List[str], List[str]]:
    lines = []
    file_names = []
    for file_name in glob.iglob(path):
        file_names.append(file_name)
        with open(file_name, "r") as f:
            lines.extend(f.readlines())
    return lines, file_names


def read_logs_from_url(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text.splitlines()

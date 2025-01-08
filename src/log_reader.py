import glob
from typing import List


def read_logs_from_files(path) -> List:
    lines = []
    for file_name in glob.iglob(path):
        with open(file_name, "r") as f:
            lines.extend(f.readlines())
    return lines

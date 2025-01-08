import requests


def read_logs_from_file(file_path):
    with open(file_path, "r") as file:
        return file.readlines()


def read_logs_from_url(url):
    response = requests.get(url)
    response.raise_for_status()
    return response.text.splitlines()

# log_reader.py
import glob
from typing import List, Tuple, AsyncIterator
import requests
from exceptions import FileReadError


def read_logs_from_files(path) -> Tuple[List[str], List[str]]:
    """
    Синхронное чтение всех файлов по шаблону path (например, logs/*.log).
    Возвращает (список всех строк, список имен файлов).
    """
    lines: List[str] = []
    file_names: List[str] = []
    try:
        for file_name in glob.iglob(path):
            file_names.append(file_name)
            with open(file_name, "r", encoding="utf-8") as f:
                lines.extend(f.readlines())
    except OSError as e:
        # Оборачиваем в FileReadError
        raise FileReadError(f"Ошибка чтения файлов по пути {path}: {e}") from e
    return lines, file_names


def read_logs_from_url(url):
    """
    Синхронное чтение логов по HTTP/HTTPS.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        raise FileReadError(f"Ошибка чтения логов по URL {url}: {e}") from e
    return response.text.splitlines()


# ====== Асинхронное чтение одного файла (tail-подобное) ======

import asyncio
import os

try:
    import aiofiles
except ImportError:
    aiofiles = None  # Если не установлен, async-режим работать не будет


async def stream_logs_from_file_async(path: str, poll_interval: float = 0.5) -> AsyncIterator[str]:
    """
    Асинхронно "подписываемся" на лог-файл.
    Читаем из конца, по мере появления новых строк (tail -f).

    :param path: путь к существующему файлу
    :param poll_interval: периодичность проверки новых данных в секундах
    """
    if aiofiles is None:
        raise RuntimeError("aiofiles не установлен, установите его через 'pip install aiofiles'.")

    if not os.path.exists(path):
        raise FileReadError(f"Файл не найден: {path}")

    # Открываем файл и перемещаемся в конец
    async with aiofiles.open(path, "r", encoding="utf-8") as f:
        await f.seek(0, 2)
        buffer = ""
        while True:
            chunk = await f.read(4096)
            if not chunk:
                await asyncio.sleep(poll_interval)
                continue
            buffer += chunk
            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                yield line

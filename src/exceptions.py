# exceptions.py

class InvalidLogFormatError(ValueError):
    """
    Строка лога не соответствует ожидаемому формату.
    Наследуемся от ValueError, чтобы при желании можно было
    перехватывать оба типа ошибок.
    """


class FileReadError(IOError):
    """
    Ошибка чтения лог-файла (локальный диск или HTTP-URL).
    """

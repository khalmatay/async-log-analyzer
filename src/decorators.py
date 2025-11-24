# decorators.py
import functools
import logging
import time

logger = logging.getLogger(__name__)


def logged(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        logger.debug("CALL %s args=%s kwargs=%s", func.__name__, args, kwargs)
        return func(*args, **kwargs)
    return wrapper


def timed(func):

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            duration_ms = (time.perf_counter() - start) * 1000
            logger.info("TIMED %s: %.2f ms", func.__name__, duration_ms)
    return wrapper

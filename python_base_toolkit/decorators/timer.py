import time
from collections.abc import Callable
from functools import wraps
from typing import Any

from custom_python_logger import get_logger

from python_base_toolkit.consts.general import LOGGER_NAME

logger = get_logger(LOGGER_NAME)


class Timer:
    def __init__(self, name: str | None = None) -> None:
        self.name = name
        self.start_time: float | None = None
        self.end_time: float | None = None
        self.elapsed_time: float | None = None

    def __enter__(self) -> "Timer":
        self.start_time = time.perf_counter()
        logger.info(f"Timer started for function: {self.name}")
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc_value: BaseException | None, exc_traceback: object
    ) -> None:
        if self.start_time is None:
            raise RuntimeError("Timer was stopped before it was started")
        self.end_time = time.perf_counter()
        self.elapsed_time = self.end_time - self.start_time
        logger.info(f"Timer stopped for function: {self.name}")
        logger.info(f"Elapsed time for function: {self.name}: {self.elapsed_time}")


def timer(func: Callable[..., Any]) -> Callable[..., Any]:
    @wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        with Timer(func.__name__):
            return func(*args, **kwargs)

    return wrapper

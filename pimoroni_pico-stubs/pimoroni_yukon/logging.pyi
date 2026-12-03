from __future__ import annotations

from typing import Any, Mapping

LOG_NONE = 0
LOG_WARN = 1
LOG_INFO = 2
LOG_DEBUG = 3

# Assign to this to change the level, or call Yukon.change_logging()
level: int


def warn(objects: Any = '', sep: str = '', end: str = '\n') -> None:
    ...


def info(objects: Any = '', sep: str = '', end: str = '\n') -> None:
    ...


def debug(objects: Any = '', sep: str = '', end: str = '\n') -> None:
    ...


def format_dict(section_name: str, readings: Mapping[str, Any], allowed: str | tuple[str, ...] | list[str] | None, excluded: str | tuple[str, ...] | list[str] | None) -> str:
    ...

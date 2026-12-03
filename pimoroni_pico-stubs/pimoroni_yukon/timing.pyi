from __future__ import annotations

from _mpy_shed.time_mp import _TicksMs
from time import ticks_add as ticks_add, ticks_diff as ticks_diff, ticks_ms as ticks_ms


class RollingTime:
    """Advances a target tick count by fixed intervals, for consistent timing."""
    def __init__(self):
        self.ticks: _TicksMs

    def reset(self) -> None:
        ...

    def advance(self, seconds: float) -> None:
        ...

    def advance_ms(self, ms: float) -> None:
        ...

    def reached(self) -> bool:
        ...

    def value(self) -> _TicksMs:
        ...


class TimeChecker:
    """Reports whether an interval has elapsed, catching up if checks are missed."""
    def __init__(self, interval: float = 1.0):
        self.interval: int
        self.ticks: _TicksMs

    def restart(self) -> None:
        ...

    def new_interval(self, interval: float) -> None:
        ...

    def new_interval_ms(self, interval: float) -> None:
        ...

    def check(self) -> bool:
        ...

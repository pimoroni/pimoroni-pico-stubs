from __future__ import annotations

from collections import OrderedDict
from typing import Any, Callable, TYPE_CHECKING

if TYPE_CHECKING:
    from pimoroni_yukon import Slot

_Filter = str | tuple[str, ...] | list[str] | None

ADC_LOW = 0
ADC_HIGH = 1
ADC_FLOAT = 2
IO_LOW = False
IO_HIGH = True


class YukonModule:
    """
    Base class for modules. Subclass this to support a custom module.

    A subclass can call the double-underscore read methods, since MicroPython does not mangle
    private names. A type checker still mangles the call and reports it as unresolved.
    """
    NAME = "Unknown"

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        """Return whether the given slot address belongs to this module type."""
        ...

    def __init__(self):
        self.slot: Slot | None

    def initialise(self, slot: Slot, adc1_func: Callable[..., float], adc2_func: Callable[..., float]) -> None:
        ...

    def is_initialised(self) -> bool:
        ...

    def deregister(self) -> None:
        ...

    def reset(self) -> None:
        ...

    def __read_adc1(self, samples: int = 1) -> float:
        ...

    def __read_adc2(self, samples: int = 1) -> float:
        ...

    def __read_adc2_as_temp(self, samples: int = 1) -> float:
        ...

    def assign_monitor_action(self, callback_function: Callable[..., None] | None) -> None:
        ...

    def monitor(self) -> None:
        ...

    def get_readings(self) -> OrderedDict[str, Any]:
        ...

    def get_formatted_readings(self, allowed: _Filter = None, excluded: _Filter = None) -> str:
        ...

    def print_readings(self, allowed: _Filter = None, excluded: _Filter = None) -> None:
        ...

    def process_readings(self) -> None:
        ...

    def clear_readings(self) -> None:
        ...

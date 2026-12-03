from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from machine import Pin

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class DualOutputModule(YukonModule):
    NAME = "Dual Switched Output"
    OUTPUT_1 = 0
    OUTPUT_2 = 1
    NUM_OUTPUTS = 2
    TEMPERATURE_THRESHOLD = 70.0

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, halt_on_not_pgood: bool = False):
        self.halt_on_not_pgood: bool
        self.outputs: list[Pin]

    def initialise(self, slot: Slot, adc1_func: Callable[..., float], adc2_func: Callable[..., float]) -> None:
        ...

    def reset(self) -> None:
        ...

    def enable(self, output: int | None = None) -> None:
        """Enable one output, or both when output is None."""
        ...

    def disable(self, output: int | None = None) -> None:
        """Disable one output, or both when output is None."""
        ...

    def is_enabled(self, output: int | None = None) -> bool:
        ...

    @property
    def output1(self) -> Pin:
        ...

    @property
    def output2(self) -> Pin:
        ...

    def read_power_good1(self) -> bool:
        ...

    def read_power_good2(self) -> bool:
        ...

    def read_temperature(self, samples: int = 1) -> float:
        ...

    def monitor(self) -> None:
        ...

    def get_readings(self) -> OrderedDict[str, float]:
        ...

    def process_readings(self) -> None:
        ...

    def clear_readings(self) -> None:
        ...

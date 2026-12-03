from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from machine import Pin

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class BenchPowerModule(YukonModule):
    NAME = "Bench Power"

    PWM_MIN = 0.3
    PWM_MAX = 0.0
    VOLTAGE_AT_PWM_MIN = 0.6017
    VOLTAGE_AT_PWM_MID = 6.4864
    VOLTAGE_AT_PWM_MAX = 12.4303
    MEASURED_AT_PWM_MIN = 0.1439
    MEASURED_AT_PWM_MID = 1.3094
    MEASURED_AT_PWM_MAX = 2.4976

    TEMPERATURE_THRESHOLD = 80.0

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, halt_on_not_pgood: bool = False):
        self.halt_on_not_pgood: bool

        # Assigned during initialise(), for user code to drive directly
        self.FAST3: Pin
        self.FAST4: Pin

    def initialise(self, slot: Slot, adc1_func: Callable[..., float], adc2_func: Callable[..., float]) -> None:
        ...

    def reset(self) -> None:
        ...

    def enable(self) -> None:
        ...

    def disable(self) -> None:
        ...

    def is_enabled(self) -> bool:
        ...

    def set_voltage(self, voltage: float) -> None:
        ...

    def set_percent(self, percent: float) -> None:
        ...

    def read_voltage(self, samples: int = 1) -> float:
        ...

    def read_power_good(self) -> bool:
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

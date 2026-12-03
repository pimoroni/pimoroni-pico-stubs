from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from machine import Pin
from motor import Motor

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class DualMotorModule(YukonModule):
    NAME = "Dual Motor"
    NUM_MOTORS = 2
    MOTOR_1 = 0
    MOTOR_2 = 1
    FAULT_THRESHOLD = 0.1
    DEFAULT_FREQUENCY = 25000
    TEMPERATURE_THRESHOLD = 70.0

    CURRENT_LIMIT_1 = 0.161
    CURRENT_LIMIT_2 = 0.251
    CURRENT_LIMIT_3 = 0.444
    CURRENT_LIMIT_4 = 0.786
    CURRENT_LIMIT_5 = 1.143
    CURRENT_LIMIT_6 = 1.611
    CURRENT_LIMIT_7 = 1.890
    CURRENT_LIMIT_8 = 2.153
    CURRENT_LIMIT_9 = 2.236
    MIN_CURRENT_LIMIT = CURRENT_LIMIT_1
    DEFAULT_CURRENT_LIMIT = CURRENT_LIMIT_3
    MAX_CURRENT_LIMIT = CURRENT_LIMIT_9

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, frequency: float = 25000, current_limit: float = 0.444, init_motors: bool = True):
        self.motors: list[Motor]                # Set by initialise() when init_motors is True
        self.motor_pins: list[tuple[Pin, Pin]]  # Set by initialise() when init_motors is False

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

    def current_limit(self) -> float:
        ...

    def set_current_limit(self, amps: float) -> None:
        """Set the limit to the nearest of the nine CURRENT_LIMIT levels."""
        ...

    @property
    def motor1(self) -> Motor:
        ...

    @property
    def motor2(self) -> Motor:
        ...

    def read_fault(self) -> bool:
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

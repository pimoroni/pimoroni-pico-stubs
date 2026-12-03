from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from machine import Pin
from servo import Servo

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class QuadServoRegModule(YukonModule):
    NAME = "Quad Servo Regulated"
    SERVO_1 = 0
    SERVO_2 = 1
    SERVO_3 = 2
    SERVO_4 = 3
    NUM_SERVOS = 4
    TEMPERATURE_THRESHOLD = 80.0

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, init_servos: bool = True, halt_on_not_pgood: bool = False):
        self.halt_on_not_pgood: bool

        self.servos: list[Servo]                    # Set by initialise() when init_servos is True
        self.servo_pins: tuple[Pin, Pin, Pin, Pin]  # Set by initialise() when init_servos is False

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

    @property
    def servo1(self) -> Servo:
        ...

    @property
    def servo2(self) -> Servo:
        ...

    @property
    def servo3(self) -> Servo:
        ...

    @property
    def servo4(self) -> Servo:
        ...

    def read_power_good(self) -> bool:
        ...

    def read_temperature(self) -> float:
        ...

    def monitor(self) -> None:
        ...

    def get_readings(self) -> OrderedDict[str, float]:
        ...

    def process_readings(self) -> None:
        ...

    def clear_readings(self) -> None:
        ...

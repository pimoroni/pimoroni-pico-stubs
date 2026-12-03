from __future__ import annotations

from typing import Callable, TYPE_CHECKING

from machine import Pin
from servo import Servo

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class QuadServoDirectModule(YukonModule):
    NAME = "Quad Servo Direct"
    SERVO_1 = 0
    SERVO_2 = 1
    SERVO_3 = 2
    SERVO_4 = 3
    NUM_SERVOS = 4

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, init_servos: bool = True):
        self.servos: list[Servo]                    # Set by initialise() when init_servos is True
        self.servo_pins: tuple[Pin, Pin, Pin, Pin]  # Set by initialise() when init_servos is False

    def initialise(self, slot: Slot, adc1_func: Callable[..., float], adc2_func: Callable[..., float]) -> None:
        ...

    def reset(self) -> None:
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

    def read_adc1(self, samples: int = 1) -> float:
        ...

    def read_adc2(self, samples: int = 1) -> float:
        ...

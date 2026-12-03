from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from encoder import Encoder
from machine import Pin
from motor import Motor

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class BigMotorModule(YukonModule):
    NAME = "Big Motor + Encoder"
    NUM_MOTORS = 1
    DEFAULT_FREQUENCY = 25000
    DEFAULT_COUNTS_PER_REV = 12
    TEMPERATURE_THRESHOLD = 80.0
    CURRENT_THRESHOLD = 25.0
    SHUNT_RESISTOR = 0.001
    GAIN = 80

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, frequency: float = 25000, encoder_pio: int = 0, encoder_sm: int = 0, counts_per_rev: float = 12, init_motor: bool = True, init_encoder: bool = True):
        self.motor: Motor                       # Set by initialise() when init_motor is True
        self.motor_pins: tuple[Pin, Pin]        # Set by initialise() when init_motor is False

        self.encoder: Encoder                   # Set by initialise() when init_encoder is True
        self.encoder_pins: tuple[Pin, Pin]      # Set by initialise() when init_encoder is False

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

    def read_fault(self) -> bool:
        ...

    def read_current(self, samples: int = 1) -> float:
        """Return the motor current, or 0.0 when the module is disabled."""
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

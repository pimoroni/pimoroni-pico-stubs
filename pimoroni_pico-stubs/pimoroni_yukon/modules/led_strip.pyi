from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from plasma import APA102, WS2812

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class LEDStripModule(YukonModule):
    NAME = "LED Strip"
    NEOPIXEL = 0
    DUAL_NEOPIXEL = 1
    DOTSTAR = 2
    STRIP_1 = 0       # Only for DUAL_NEOPIXEL strip_type
    STRIP_2 = 1       # Only for DUAL_NEOPIXEL strip_type
    NUM_STRIPS = 1    # Becomes 2 with the DUAL_NEOPIXEL strip_type
    TEMPERATURE_THRESHOLD = 80.0

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, strip_type: int, pio: int, sm: int, num_leds: int | list[int] | tuple[int, int], brightness: float = 1.0, halt_on_not_pgood: bool = False):
        self.halt_on_not_pgood: bool

        # strip for the NEOPIXEL and DOTSTAR types, strips for DUAL_NEOPIXEL
        self.strip: WS2812 | APA102
        self.strips: list[WS2812]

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
    def strip1(self) -> WS2812:
        """Only accessible with the DUAL_NEOPIXEL strip_type."""
        ...

    @property
    def strip2(self) -> WS2812:
        """Only accessible with the DUAL_NEOPIXEL strip_type."""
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

from __future__ import annotations

from collections import OrderedDict
from typing import Callable, TYPE_CHECKING

from pimoroni_yukon.devices.audio import WavPlayer

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class AudioAmpModule(YukonModule):
    NAME = "Audio Amp"
    AMP_I2C_ADDRESS = 0x38
    TEMPERATURE_THRESHOLD = 50.0

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, i2s_id: int):
        # None until initialise() runs, but typed bare so post-initialisation use checks cleanly
        self.player: WavPlayer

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

    def exit_soft_shutdown(self) -> None:
        """Wake the amp after a play. Adds around 16ms."""
        ...

    def set_volume(self, volume: float) -> None:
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

    def write_i2c_reg(self, register: int, data: int) -> None:
        ...

    def read_i2c_reg(self, register: int) -> int:
        ...

    def detect_i2c(self) -> int:
        ...

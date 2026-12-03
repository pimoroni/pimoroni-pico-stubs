from __future__ import annotations

from typing import Callable, TYPE_CHECKING

from machine import Pin, UART

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class Duplexer:
    """Switches the half-duplex servo bus between sending and receiving."""
    def __init__(self, tx_to_data: Pin, rx_to_data: Pin, active_low: bool = False):
        ...

    def reset(self) -> None:
        ...

    def send_on_data(self) -> None:
        ...

    def receive_on_data(self) -> None:
        ...


class SerialServoModule(YukonModule):
    NAME = "Serial Bus Servo"
    DEFAULT_BAUDRATE = 115200

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, baudrate: int = 115200):
        self.uart: UART
        self.duplexer: Duplexer

    def initialise(self, slot: Slot, adc1_func: Callable[..., float], adc2_func: Callable[..., float]) -> None:
        """The UART is derived from the slot ID, so slots sharing a peripheral raise ValueError."""
        ...

    def reset(self) -> None:
        ...

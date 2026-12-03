from __future__ import annotations

from typing import Callable, TYPE_CHECKING

from .common import YukonModule

if TYPE_CHECKING:
    from pimoroni_yukon import Slot


class RM2WirelessModule(YukonModule):
    NAME = "RM2 Wireless"

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self):
        """Raises RuntimeError on a build without wireless networking support."""
        ...

    def initialise(self, slot: Slot, adc1_func: Callable[..., float], adc2_func: Callable[..., float]) -> None:
        """Raises RuntimeError unless the module is in Slot 5."""
        ...

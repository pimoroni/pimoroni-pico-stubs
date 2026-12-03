from __future__ import annotations

from .common import YukonModule


class ProtoPotModule(YukonModule):
    NAME = "Proto Potentiometer"

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self):
        ...

    def read(self) -> float:
        ...


class ProtoPotModule2(YukonModule):
    """Reads a potentiometer on ADC2, correcting for the onboard pull-up."""
    NAME = "Proto Potentiometer 2"
    PULLUP = 5100

    @staticmethod
    def is_module(adc1_level: int, adc2_level: int, slow1: bool, slow2: bool, slow3: bool) -> bool:
        ...

    def __init__(self, pot_resistance: float):
        self.sum: float
        self.const_a: float
        self.const_b: float
        self.const_c: float

    def read(self) -> float:
        ...

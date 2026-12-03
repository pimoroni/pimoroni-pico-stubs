from __future__ import annotations

from _mpy_shed.time_mp import _TicksMs
from collections import OrderedDict
from typing import Callable, NamedTuple

from machine import I2C, Pin

from pimoroni_yukon.modules.common import YukonModule
from pimoroni_yukon.timing import ticks_add as ticks_add, ticks_diff as ticks_diff, ticks_ms as ticks_ms

# Names accepted by the `allowed` and `excluded` reading filters
_Filter = str | tuple[str, ...] | list[str] | None

YUKON_VERSION: str


class Slot(NamedTuple):
    ID: int
    FAST1: Pin
    FAST2: Pin
    FAST3: Pin
    FAST4: Pin
    SLOW1: Pin
    SLOW2: Pin
    SLOW3: Pin
    ADC1_ADDR: int
    ADC2_THERM_ADDR: int


SLOT1: Slot
SLOT2: Slot
SLOT3: Slot
SLOT4: Slot
SLOT5: Slot
SLOT6: Slot

GP26: Pin
GP27: Pin

LCD_CS: Pin
LCD_DC: Pin
LCD_BL: Pin


class Yukon:
    """Yukon class."""
    SWITCH_A = 0
    SWITCH_B = 1
    SWITCH_A_NAME = 'A'
    SWITCH_B_NAME = 'B'
    SWITCH_USER = 2
    NUM_SLOTS = 6

    DEFAULT_VOLTAGE_LIMIT = 17.2
    VOLTAGE_LOWER_LIMIT = 4.8
    VOLTAGE_ZERO_LEVEL = 0.2
    VOLTAGE_SHORT_LEVEL = 0.5
    DEFAULT_CURRENT_LIMIT = 20
    DEFAULT_TEMPERATURE_LIMIT = 80
    ABSOLUTE_MAX_VOLTAGE_LIMIT = 18
    UNDERVOLTAGE_COUNT_LIMIT = 3

    DETECTION_SAMPLES = 64
    DETECTION_ADC_LOW = 0.2
    DETECTION_ADC_HIGH = 3.2

    CURRENT_SENSE_ADDR = 12      # 0b1100
    TEMP_SENSE_ADDR = 13         # 0b1101
    VOLTAGE_OUT_SENSE_ADDR = 14  # 0b1110
    VOLTAGE_IN_SENSE_ADDR = 15   # 0b1111

    OUTPUT_STABLISE_TIMEOUT_US = 200000
    OUTPUT_STABLISE_TIME_US = 10000
    OUTPUT_STABLISE_V_DIFF = 0.1

    OUTPUT_DISSIPATE_TIMEOUT_S = 5
    OUTPUT_DISSIPATE_TIMEOUT_US = 5000000
    OUTPUT_DISSIPATE_TIME_US = 10000
    OUTPUT_DISSIPATE_LEVEL = 2.0

    def __init__(self, voltage_limit: float = 17.2, current_limit: float = 20, temperature_limit: float = 80, logging_level: int = 2):
        self.i2c: I2C

    def reset(self) -> None:
        ...

    def change_logging(self, logging_level: int) -> None:
        ...

    def find_slots_with(self, module_type: type[YukonModule]) -> list[int]:
        """Return the IDs of the slots a given module type was detected in."""
        ...

    def register_with_slot(self, module: YukonModule, slot: int | Slot) -> None:
        ...

    def deregister_slot(self, slot: int | Slot) -> None:
        ...

    def detect_in_slot(self, slot: int | Slot) -> type[YukonModule] | None:
        """Return the module type detected in a slot, or None if the slot is empty."""
        ...

    def verify_and_initialise(self, allow_unregistered: bool | int | Slot | list | tuple = False, allow_undetected: bool | int | Slot | list | tuple = False, allow_discrepencies: bool | int | Slot | list | tuple = False, allow_no_modules: bool = False) -> None:
        ...

    def is_pressed(self, switch: int | str) -> bool:
        ...

    def is_boot_pressed(self) -> bool:
        ...

    def is_led_on(self, switch: int | str) -> bool:
        ...

    def set_led(self, switch: int | str, value: bool) -> None:
        ...

    def enable_main_output(self) -> None:
        ...

    def disable_main_output(self) -> None:
        ...

    def is_main_output_enabled(self) -> bool:
        ...

    def read_input_voltage(self, samples: int = 1) -> float:
        ...

    def read_output_voltage(self, samples: int = 1) -> float:
        ...

    def read_current(self, samples: int = 1) -> float:
        ...

    def read_temperature(self, samples: int = 1) -> float:
        ...

    def read_slot_adc1(self, slot: Slot, samples: int = 1) -> float:
        ...

    def read_slot_adc2(self, slot: Slot, samples: int = 1) -> float:
        ...

    def assign_monitor_action(self, callback_function: Callable[[float, float, float, float], None] | None) -> None:
        """Set a callback receiving input voltage, output voltage, current and temperature on each monitor pass."""
        ...

    def monitor(self, under_voltage_counter: int = 3) -> None:
        ...

    def monitored_sleep(self, seconds: float, allowed: _Filter = None, excluded: _Filter = None, include_modules: bool = True) -> None:
        ...

    def monitored_sleep_ms(self, ms: float, allowed: _Filter = None, excluded: _Filter = None, include_modules: bool = True) -> None:
        ...

    def monitor_until_ms(self, end_ms: int | _TicksMs, allowed: _Filter = None, excluded: _Filter = None, include_modules: bool = True) -> None:
        """Monitor until a time obtained from ticks_ms(), usually via ticks_add()."""
        ...

    def monitor_once(self, allowed: _Filter = None, excluded: _Filter = None, include_modules: bool = True) -> None:
        ...

    def get_readings(self) -> OrderedDict[str, float]:
        ...

    def get_formatted_readings(self, allowed: _Filter = None, excluded: _Filter = None, include_modules: bool = True) -> str:
        ...

    def print_readings(self, allowed: _Filter = None, excluded: _Filter = None, include_modules: bool = True) -> None:
        ...

    def process_readings(self) -> None:
        ...

    def clear_readings(self) -> None:
        ...

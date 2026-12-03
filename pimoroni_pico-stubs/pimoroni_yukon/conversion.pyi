from __future__ import annotations

# Input Voltage Conversion
VOLTAGE_IN_MIN = 5.0
VOLTAGE_IN_MAX = 17.0

MEASURED_AT_VOLTAGE_IN_ZERO = 432
MEASURED_AT_VOLTAGE_IN_MIN = 13677
MEASURED_AT_VOLTAGE_IN_MAX = 45874

MEASURED_TO_VOLTAGE_IN_MAX_MIN: float
MEASURED_TO_VOLTAGE_IN_MIN_ZERO: float

# Output Voltage Conversion
VOLTAGE_OUT_MIN = 5.0
VOLTAGE_OUT_MAX = 17.0

MEASURED_AT_VOLTAGE_OUT_ZERO = 579
MEASURED_AT_VOLTAGE_OUT_MIN = 13760
MEASURED_AT_VOLTAGE_OUT_MAX = 45636

MEASURED_TO_VOLTAGE_OUT_MAX_MIN: float
MEASURED_TO_VOLTAGE_OUT_MIN_ZERO: float

# Current Conversion
CURRENT_MIN = 0.03
CURRENT_MID = 1.0
CURRENT_MAX = 15.0

MEASURED_AT_CURRENT_MIN = 397
MEASURED_AT_CURRENT_MID = 1015
MEASURED_AT_CURRENT_MAX = 14255

MEASURED_TO_CURRENT_MAX_MID: float
MEASURED_TO_CURRENT_MID_MIN: float

# Temperature Conversion
ADC_REF = 3.3
ZERO_TEMP = 273.15
ROOM_TEMP: float
PULLUP_RESISTANCE = 5100
RESISTANCE_AT_ROOM_TEMP = 10000.0
BETA = 3435


def u16_to_voltage_in(u16: float) -> float:
    ...


def u16_to_voltage_out(u16: float) -> float:
    ...


def u16_to_current(u16: float) -> float:
    ...


def analog_to_temp(sense: float) -> float:
    """Convert a thermistor voltage to degrees centigrade."""
    ...

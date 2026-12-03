"""
Classes and functions for controlling LewanSoul/HiWonder
LX servos (tested on LX-16A and LX-224HV) via Yukon's
Serial Bus Servo module.
"""

from __future__ import annotations

from typing import Any, NamedTuple

from machine import Pin, UART

from pimoroni_yukon.modules.serial_servo import Duplexer

BAUD_RATE = 115200


class Command(NamedTuple):
    value: int
    length: int


def checksum(buffer: bytes | bytearray) -> int:
    ...


def send(id: int, uart: UART, duplexer: Duplexer, command: Command, fmt: str = "", *data: Any) -> None:
    ...


def wait_for_send(uart: UART) -> None:
    ...


def handle_receive(uart: UART) -> bytearray | None:
    """Return the payload of the next valid frame, or None if none arrived."""
    ...


def receive(id: int, uart: UART, duplexer: Duplexer, timeout: float, fmt: str = "") -> Any:
    """Raises TimeoutError if no reply starts within timeout seconds, and returns None for an invalid reply."""
    ...


class LXServo:
    """
    Controls one servo on the bus. Its readers raise TimeoutError if the servo does not reply,
    and return NAN, or None from those that return a raw byte, if the reply is invalid.
    """
    SERVO_MODE = 0
    MOTOR_MODE = 1
    DEFAULT_READ_TIMEOUT = 1.0

    OVER_TEMPERATURE = 0b001
    OVER_VOLTAGE = 0b010
    OVER_LOADED = 0b100

    BROADCAST_ID = 0xFE

    def __init__(self, id: int, uart: UART, duplexer: Duplexer, timeout: float = 1.0, debug_pin: Pin | None = None):
        ...

    @property
    def id(self) -> int:
        ...

    @staticmethod
    def detect(id: int, uart: UART, duplexer: Duplexer, timeout: float = 1.0) -> bool:
        ...

    def verify_id(self) -> None:
        ...

    def change_id(self, new_id: int) -> None:
        ...

    def enable(self) -> None:
        ...

    def disable(self) -> None:
        ...

    def is_enabled(self) -> bool:
        ...

    def mode(self) -> int | float:
        ...

    def move_to(self, angle: float, duration: float) -> None:
        ...

    def queue_move(self, angle: float, duration: float) -> None:
        ...

    def start_queued(self) -> None:
        ...

    def drive_at(self, speed: float) -> None:
        ...

    def last_move(self) -> tuple[float, float]:
        ...

    def last_speed(self) -> float:
        ...

    def stop(self) -> None:
        ...

    def is_led_on(self) -> bool:
        ...

    def set_led(self, value: bool) -> None:
        ...

    def read_angle(self) -> float:
        ...

    def read_voltage(self) -> float:
        ...

    def read_temperature(self) -> int | None:
        ...

    def angle_offset(self) -> float:
        ...

    def try_angle_offset(self, offset: float) -> None:
        """Apply an offset without storing it. Call save_angle_offset() to keep it."""
        ...

    def save_angle_offset(self) -> None:
        ...

    def angle_limits(self) -> tuple[float, float]:
        ...

    def voltage_limits(self) -> tuple[float, float]:
        ...

    def temperature_limit(self) -> int | None:
        ...

    def set_angle_limits(self, lower: float, upper: float) -> None:
        ...

    def set_voltage_limits(self, lower: float, upper: float) -> None:
        ...

    def set_temperature_limit(self, limit: int) -> None:
        ...

    def fault_config(self) -> int | None:
        ...

    def configure_faults(self, conditions: int) -> None:
        ...


class LXServoBroadcaster:
    """Sends commands to every servo on the bus at once. No replies are read."""
    def __init__(self, uart: UART, duplexer: Duplexer, timeout: float = 1.0, debug_pin: Pin | None = None):
        ...

    def enable_all(self) -> None:
        ...

    def disable_all(self) -> None:
        ...

    def move_all_to(self, angle: float, duration: float) -> None:
        ...

    def queue_move_all(self, angle: float, duration: float) -> None:
        ...

    def start_all_queued(self) -> None:
        ...

    def drive_all_at(self, speed: float) -> None:
        ...

    def stop_all(self) -> None:
        ...

    def set_all_leds(self, value: bool) -> None:
        ...

    def try_all_angle_offsets(self, offset: float) -> None:
        ...

    def save_all_angle_offsets(self) -> None:
        ...

    def set_all_angle_limits(self, lower: float, upper: float) -> None:
        ...

    def set_all_voltage_limits(self, lower: float, upper: float) -> None:
        ...

    def set_all_temperature_limits(self, upper: int) -> None:
        ...

    def configure_all_faults(self, conditions: int) -> None:
        ...

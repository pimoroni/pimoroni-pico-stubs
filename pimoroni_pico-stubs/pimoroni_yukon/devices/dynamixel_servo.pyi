"""
Classes and functions for controlling Dynamixel AX series
servos via Yukon's Serial Bus Servo module.
"""

from __future__ import annotations

from typing import Any

from machine import Pin, UART

from pimoroni_yukon.modules.serial_servo import Duplexer

BAUD_RATE = 1000000


def wait_for_send(uart: UART) -> None:
    ...


def calculate_checksum(id: int, length: int, instruction: int, parameters: list[int] | None) -> int:
    ...


def receive_packet(uart: UART, expected_id: int | None, duplexer: Duplexer, timeout_ms: float, check_id: bool = True) -> dict[str, Any] | None:
    """Return the status packet as a dict of id, error and params. Raises TimeoutError."""
    ...


def send_packet(uart: UART, id: int, duplexer: Duplexer, instruction: int, parameters: list[int] | None = None) -> None:
    ...


class AXServo:
    SERVO_MODE = 0
    MOTOR_MODE = 1

    DEFAULT_READ_TIMEOUT = 50.0

    INST_PING = 0x01
    INST_READ = 0x02
    INST_WRITE = 0x03
    INST_REG_WRITE = 0x04
    INST_ACTION = 0x05

    REG_ID = 0x03
    TORQUE_ENABLE = 0x18
    LED = 0x19
    CW_ANGLE_LIMIT = 0x06
    CCW_ANGLE_LIMIT = 0x08
    TEMP_LIMIT = 0x0B
    DOWN_LIMIT_VOLTAGE = 0x0C
    UP_LIMIT_VOLTAGE = 0x0D
    ADDR_ALARM_LED = 0x11
    ADDR_ALARM_SHUTDOWN = 0x12
    GOAL_POS = 0x1E
    GOAL_SPEED = 0x20
    TORQUE_LIMIT = 0x22
    PUNCH = 0x30
    BROADCAST_ID = 0xFE
    ADDR_PRESENT_POS = 0x24
    ADDR_PRESENT_VOLT = 0x2A
    ADDR_PRESENT_TEMP = 0x2B

    def __init__(self, id: int, uart: UART, duplexer: Duplexer, timeout: float = 50.0, debug_pin: Pin | None = None):
        ...

    @property
    def id(self) -> int:
        ...

    @staticmethod
    def detect(id: int, uart: UART, duplexer: Duplexer, timeout: float = 50.0) -> bool:
        """
        determine whether a servo with a given id is connected

        :id: the servo ID to try and detect
        :uart: the uart connection for the serial servo module
        :duplexer: the switch between send and receive on the uart
        :return: True if a servo with the given id is detected, False otherwise.
        """
        ...

    def verify_id(self) -> None:
        ...

    def change_id(self, new_id: int) -> None:
        """
        change the id of a servo to new_id

        :new_id: the id to set
        """
        ...

    def enable(self) -> None:
        ...

    def disable(self) -> None:
        ...

    def is_enabled(self) -> int:
        ...

    def mode(self) -> int:
        """
        reports whether the servo is in SERVO mode or MOTOR mode.

        :return: whether the servo is in AXServo.SERVO_MODE or AXServo.MOTOR_MODE
        """
        ...

    def move_to(self, angle: float, deg_per_sec: float) -> None:
        """
        moves the servo to a particular angle at a given speed, will switch to AXServo.SERVO_MODE
        if currently in AXServo.MOTOR_MODE.

        :angle: the angle to move to in degrees, between -150 and 150 unless other angle limits have been set
        :deg_per_sec: the speed to move at in degrees per second. Specify 0 to move at hardware limits.
        """
        ...

    def queue_move(self, angle: float, deg_per_sec: float) -> None:
        """
        queues a move for the servo to a particular angle at a given speed.

        :angle: the angle to move to in degrees, between -150 and 150 unless other angle limits have been set
        :deg_per_sec: the speed to move at in degrees per second. Specify 0 to move at hardware limits.
        """
        ...

    def start_queued(self) -> None:
        """
        starts a previous queued servo move.
        """
        ...

    def drive_at(self, speed: float) -> None:
        """
        make the servo drive forwards or backwards in MOTOR mode.

        :speed: forward or backwards speed between -1.0 (CCW) to 1.0 (CW)
        """
        ...

    def last_move(self) -> tuple[float, float]:
        """
        report the last position and speed that the servo was asked to move to

        :return: the angle in degrees and speed in deg/sec that the servo was asked to move to
        """
        ...

    def last_speed(self) -> float:
        """
        report the last speed that the servo was asked to move at

        :return: the last speed that the servo was asked to move
        at as a percentage between -1.0 and 1.0
        """
        ...

    def stop(self) -> None:
        ...

    def is_led_on(self) -> int:
        ...

    def set_led(self, value: int) -> None:
        ...

    def read_angle(self) -> float:
        """
        read the current angle of the servo

        :return: The current servo angle between -150 and 150 degrees
        """
        ...

    def read_voltage(self) -> float:
        ...

    def torque_limit(self) -> int:
        ...

    def punch(self) -> int:
        ...

    def read_temperature(self) -> int:
        ...

    def angle_limits(self) -> tuple[float, float]:
        """
        :return: the lower (counter clockwise) and upper (clockwise) limits as degrees
        """
        ...

    def voltage_limits(self) -> tuple[float, float]:
        """
        :return: the lower and upper voltage limits (in Volts)
        """
        ...

    def temperature_limit(self) -> int:
        """
        :return: the upper temperature limit in degrees centigrade.
        """
        ...

    def set_angle_limits(self, lower_degrees: float, upper_degrees: float) -> None:
        ...

    def set_torque_limit(self, torque_limit: float) -> None:
        ...

    def set_punch(self, punch: float) -> None:
        ...

    def set_voltage_limits(self, low_v: float, high_v: float) -> None:
        ...

    def set_temperature_limit(self, limit: int) -> None:
        ...

    def fault_config(self) -> tuple[int, int]:
        ...

    def configure_faults(self, led_bits: int | None = None, shutdown_bits: int | None = None) -> None:
        """
        Updates LED or Shutdown behavior. Pass None to keep current.
        """
        ...


class AXServoBroadcaster:
    """Sends commands to every servo on the bus at once. No replies are read."""
    def __init__(self, uart: UART, duplexer: Duplexer, timeout: float = 50.0, debug_pin: Pin | None = None):
        ...

    def enable_all(self) -> None:
        ...

    def disable_all(self) -> None:
        ...

    def move_all_to(self, angle: float, deg_per_sec: float) -> None:
        ...

    def queue_move_all(self, angle: float, deg_per_sec: float) -> None:
        ...

    def start_all_queued(self) -> None:
        ...

    def drive_all_at(self, speed: float) -> None:
        ...

    def set_all_leds(self, value: int) -> None:
        ...

    def set_all_angle_limits(self, lower: float, upper: float) -> None:
        ...

    def set_all_voltage_limits(self, lower: float, upper: float) -> None:
        ...

    def set_all_temperature_limits(self, upper: int) -> None:
        ...

    def set_all_punch(self, punch: float) -> None:
        ...

    def set_all_torque_limit(self, torque: float) -> None:
        ...

    def configure_all_faults(self, led_bits: int, shutdown_bits: int) -> None:
        ...

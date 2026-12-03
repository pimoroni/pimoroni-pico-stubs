from __future__ import annotations

from machine import Pin
from motor import Motor


class OkayStepper:
    """Drives a bipolar stepper from two motor channels, microstepping on a timer."""
    DEFAULT_CURRENT_SCALE = 0.5
    HOLD_CURRENT_PERCENT = 0.2

    STEP_PHASES = 4
    DEFAULT_MICROSTEPS = 8

    def __init__(self, motor_a: Motor, motor_b: Motor, alt_motor_a: Motor | None = None, alt_motor_b: Motor | None = None, steps_per_unit: float = 1.0, current_scale: float = 0.5, microsteps: int = 8, debug_pin: Pin | None = None):
        ...

    def hold(self) -> None:
        ...

    def release(self) -> None:
        """Stop the timer and disable the motors. Call before dropping the object."""
        ...

    def is_moving(self) -> bool:
        ...

    def wait_for_move(self) -> None:
        ...

    def move_to_step(self, step: float, duration: float, debug: bool = False) -> None:
        ...

    def move_by_steps(self, steps: float, duration: float, debug: bool = False) -> None:
        ...

    def move_to(self, unit: float, duration: float, debug: bool = False) -> None:
        ...

    def move_by(self, units: float, duration: float, debug: bool = False) -> None:
        ...

    def steps(self) -> float:
        ...

    def units(self) -> float:
        ...

    def step_diff(self, step: float) -> float:
        ...

    def unit_diff(self, unit: float) -> float:
        ...

    def zero_position(self) -> None:
        ...

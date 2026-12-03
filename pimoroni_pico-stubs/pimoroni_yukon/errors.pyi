from __future__ import annotations


class OverVoltageError(Exception):
    """Exception to be used when a voltage value exceeds safe levels"""


class UnderVoltageError(Exception):
    """Exception to be used when a voltage value falls below safe levels"""


class OverCurrentError(Exception):
    """Exception to be used when a current value exceeds safe levels"""


class OverTemperatureError(Exception):
    """Exception to be used when a temperature value exceeds safe levels"""


class FaultError(Exception):
    """Exception to be used when a part of the system triggers a fault"""


class VerificationError(Exception):
    """Exception to be used when there is an issue verifying the installed hardware modules"""


class TimeoutError(Exception):
    """Exception to be used when an operation takes too long to complete"""

from __future__ import annotations

from .audio_amp import AudioAmpModule as AudioAmpModule
from .bench_power import BenchPowerModule as BenchPowerModule
from .big_motor import BigMotorModule as BigMotorModule
from .common import YukonModule
from .dual_motor import DualMotorModule as DualMotorModule
from .dual_output import DualOutputModule as DualOutputModule
from .led_strip import LEDStripModule as LEDStripModule
from .proto import ProtoPotModule as ProtoPotModule
from .quad_servo_direct import QuadServoDirectModule as QuadServoDirectModule
from .quad_servo_reg import QuadServoRegModule as QuadServoRegModule
from .rm2_wireless import RM2WirelessModule as RM2WirelessModule
from .serial_servo import SerialServoModule as SerialServoModule

# Detection walks this in order, so the ordering decides ties between module types
KNOWN_MODULES: tuple[type[YukonModule], ...]

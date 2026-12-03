from __future__ import annotations

from typing import BinaryIO

from machine import Pin


class WavReader:
    """Parses a WAV file's header, then reads its sample data relative to the data chunk."""
    def __init__(self, file: str):
        self.wav_file: BinaryIO
        self.format: int
        self.sample_rate: int
        self.bits_per_sample: int
        self.offset: int
        self.size: int

    def seek(self, pos: int) -> int:
        ...

    def tell(self) -> int:
        ...

    def readinto(self, buf: bytearray | memoryview) -> int:
        ...

    def close(self) -> None:
        ...


class WavPlayer:
    PLAY = 0
    PAUSE = 1
    FLUSH = 2
    STOP = 3
    NONE = 4

    MODE_WAV = 0
    MODE_TONE = 1

    TONE_SINE = 0
    TONE_SQUARE = 1
    TONE_TRIANGLE = 2

    SILENCE_BUFFER_LENGTH = 1024
    WAV_BUFFER_LENGTH = 1024
    INTERNAL_BUFFER_LENGTH = 2048

    TONE_SAMPLE_RATE = 44100
    TONE_BITS_PER_SAMPLE = 16
    TONE_FULL_WAVES = 2

    def __init__(self, id: int, sck_pin: Pin, ws_pin: Pin, sd_pin: Pin, amp_enable: int | str | Pin | None = None, ibuf_len: int = 2048, root: str = "/"):
        ...

    def set_root(self, root: str) -> None:
        ...

    def play_wav(self, wav_file: str, loop: bool = False) -> None:
        ...

    def play_tone(self, frequency: float, amplitude: float, shape: int = 0) -> None:
        ...

    def pause(self) -> None:
        ...

    def resume(self) -> None:
        ...

    def stop(self) -> None:
        ...

    def deinit(self) -> None:
        ...

    def is_playing(self) -> bool:
        ...

    def is_paused(self) -> bool:
        ...

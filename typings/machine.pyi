from collections.abc import Callable
from typing import Any, TypeAlias, overload

PinId: TypeAlias = int | str
PinHandler: TypeAlias = Callable[[Pin], Any]

@overload
def freq() -> int: ...
@overload
def freq(hz: int) -> None: ...

class Pin:
    IN: int
    OUT: int
    PULL_UP: int
    IRQ_FALLING: int

    def __init__(
        self,
        id: PinId,
        mode: int | None = ...,
        pull: int | None = ...,
        *,
        value: int | None = ...,
    ) -> None: ...
    @overload
    def value(self) -> int: ...
    @overload
    def value(self, x: int) -> None: ...
    def irq(
        self,
        handler: PinHandler | None = ...,
        trigger: int = ...,
        *,
        wake: int = ...,
    ) -> Pin: ...

class ADC:
    ATTN_11DB: int

    def __init__(self, pin: Pin | PinId, *, atten: int | None = ...) -> None: ...
    def atten(self, atten: int) -> None: ...
    def read_u16(self) -> int: ...
    def read_uv(self) -> int: ...

class I2C:
    def __init__(
        self,
        id: int,
        *,
        scl: Pin,
        sda: Pin,
        freq: int = ...,
    ) -> None: ...
    def writeto(self, addr: int, buf: bytes) -> int: ...
    def readfrom(self, addr: int, nbytes: int) -> bytes: ...

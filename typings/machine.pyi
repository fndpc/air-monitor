from typing import Any, Callable, Optional, Union, overload


PinId = Union[int, str]
PinHandler = Callable[["Pin"], Any]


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
        mode: Optional[int] = ...,
        pull: Optional[int] = ...,
        *,
        value: Optional[int] = ...,
    ) -> None: ...

    @overload
    def value(self) -> int: ...
    @overload
    def value(self, x: int) -> None: ...

    def irq(
        self,
        handler: Optional[PinHandler] = ...,
        trigger: int = ...,
        *,
        wake: int = ...,
    ) -> "Pin": ...


class ADC:
    ATTN_11DB: int

    def __init__(self, pin: Union[Pin, PinId], *, atten: Optional[int] = ...) -> None: ...
    def read_u16(self) -> int: ...
    def read_uv(self) -> int: ...

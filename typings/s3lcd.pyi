from typing import Any

BLACK: int
WHITE: int
RED: int
GREEN: int
BLUE: int
CYAN: int
MAGENTA: int
YELLOW: int
TRANSPARENT: int

RGB: Any

def color565(r: int, g: int, b: int) -> int: ...

class I80_BUS:
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

class ESPLCD:
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...

    def init(self) -> None: ...

    def fill(self, color: int) -> None: ...

    def hline(self, x: int, y: int, width: int, color: int) -> None: ...

    def vline(self, x: int, y: int, height: int, color: int) -> None: ...

    def write(
        self,
        font: Any,
        text: str,
        x: int,
        y: int,
        foreground: int,
        background: int
    ) -> int: ...

    def png(self, filename: str, x: int, y: int) -> None: ...

    def show(self) -> None: ...
import s3lcd
from machine import Pin, freq

from ui.interface import draw_ui, fill_screen


class Display:
    def __init__(self):
        """Инициализирует дисплей"""
        freq(240_000_000)
        Pin(15, Pin.OUT).value(1)
        Pin(9, Pin.OUT).value(1)
        self._backlight = Pin(38, Pin.OUT)
        self._backlight.value(1)

        bus = s3lcd.I80_BUS(
            (39, 40, 41, 42, 45, 46, 47, 48),
            dc=7,
            wr=8,
            cs=6,
            pclk=20_000_000,
            swap_color_bytes=True,
            reverse_color_bits=False,
        )
        tft = s3lcd.ESPLCD(
            bus,
            170,
            320,
            inversion_mode=True,
            color_space=s3lcd.RGB,
            reset=5,
            rotation=1,
            options=0,
        )
        tft.init()
        self._tft = tft

    def set_backlight(self, value):
        self._backlight.value(1 if value else 0)

    def clear(self):
        """Очищает экран, заливая его черным"""
        fill_screen(self._tft)
        self._tft.show()

    def show_info(self, co2, temperature, humidity, battery_lvl):
        draw_ui(self._tft, co2, temperature, humidity, battery_lvl)
        self._tft.show()

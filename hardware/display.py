from machine import Pin, freq
from time import ticks_ms, ticks_add, ticks_diff, sleep_ms
import s3lcd
from s3lcd import ESPLCD
from ui.interface import fill_screen, draw_ui

class Display():
    def __init__(self):
        """Инициализирует дисплей"""
        freq(240_000_000)
        Pin(15, Pin.OUT).value(1)
        Pin(9, Pin.OUT).value(1)
        backlight = Pin(38, Pin.OUT)
        backlight.value(1)
    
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
        self._tft = tft

    def clear(self):
        """Очищает экран, заливая его черным"""
        fill_screen(self._tft)
        self._tft.show()

    def show_info(self, co2, temperature, humidity, battery_lvl):
        draw_ui(self._tft, co2, temperature, humidity, battery_lvl)
        self._tft.show()



# -------------------------
# Автоматическое обновление
# -------------------------

def measurement_tick(timer):
    try:
        micropython.schedule(update_screen, 0)
    except RuntimeError:
        print("Update skipped: scheduler busy")


measurement_timer = Timer(-1)

# Первый запрос показаний
update_screen()

# Далее обновляем каждые 5,5 секунды
measurement_timer.init(
    period=5500,
    mode=Timer.PERIODIC,
    callback=measurement_tick
)

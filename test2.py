
import s3lcd

from machine import Pin, Timer, I2C, ADC, freq
from time import ticks_ms, ticks_diff, sleep_ms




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


# -------------------------
# Кнопка GPIO14
# -------------------------

# -------------------------
# Постоянно включённая подсветка
# -------------------------

backlight.value(1)

print("Monitor started")
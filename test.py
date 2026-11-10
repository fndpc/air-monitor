from machine import Pin, freq
from time import ticks_ms, ticks_add, ticks_diff, sleep_ms
import s3lcd


button = Pin(14, Pin.IN, Pin.PULL_UP)

SCREEN_TIMEOUT = 10_000

timer = Timer(-1)
last_press = 0

def turn_off(timer):
    backlight.value(0)

def on_button(pin):
    global last_press

    now = ticks_ms()

    # Защита от дребезга кнопки
    if ticks_diff(now, last_press) < 250:
        return

    last_press = now

    # Включаем подсветку
    backlight.value(1)

    # Перезапускаем таймер на 10 секунд
    timer.init(
        period=SCREEN_TIMEOUT,
        mode=Timer.ONE_SHOT,
        callback=turn_off
    )

backlight.value(0)

button.irq(
    trigger=Pin.IRQ_FALLING,
    handler=on_button
)
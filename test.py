import s3lcd
import manrope_extrabold_72
import manrope_medium_22
import manrope_bold_32
import manrope_medium_18
import manrope_semibold_16
from machine import Timer

BLACK = s3lcd.color565(10, 10, 10)
WHITE = s3lcd.color565(255, 255, 255)
LIGHT_GREY = s3lcd.color565(214, 214, 214)
GRAY = s3lcd.color565(61, 61, 61)
TRANSPARENT = s3lcd.TRANSPARENT


tft.fill(BLACK)
tft.png("leaf.png", 10, 44)
tft.write(manrope_extrabold_72, "741", 103, 32, WHITE, TRANSPARENT)
tft.write(manrope_medium_22, "ppm", 234, 63, LIGHT_GREY, TRANSPARENT)

tft.png("temperature.png", 19, 119)
tft.write(manrope_bold_32, "23.4", 67, 124, WHITE, TRANSPARENT)
tft.write(manrope_medium_18, "°C", 139, 131, LIGHT_GREY, TRANSPARENT)

tft.png("drop.png", 186, 119)
tft.write(manrope_bold_32, "46", 234, 124, WHITE, TRANSPARENT)
tft.write(manrope_medium_18, "%", 279, 131, LIGHT_GREY, TRANSPARENT)

tft.hline(10, 110, 300, GRAY)
tft.vline(170, 119, 42, GRAY)

tft.png("full.png", 230, 4)
tft.write(manrope_semibold_16, "85%", 276, 4, LIGHT_GREY, TRANSPARENT)

tft.show()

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
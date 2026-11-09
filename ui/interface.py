import s3lcd
from ui.data.fonts import (
    manrope_bold_32,
    manrope_extrabold_72,
    manrope_medium_18,
    manrope_medium_22,
    manrope_semibold_16,
)
import manrope_extrabold_72
import manrope_medium_22
import manrope_bold_32
import manrope_medium_18
import manrope_semibold_16

BLACK = s3lcd.color565(10, 10, 10)
WHITE = s3lcd.color565(255, 255, 255)
LIGHT_GREY = s3lcd.color565(214, 214, 214)
GRAY = s3lcd.color565(61, 61, 61)
TRANSPARENT = s3lcd.TRANSPARENT


def fill_screen(tft):
    """Заливает экран черным"""
    tft.fill(BLACK)


def draw_ui(tft, co2, temperature, humidity):
    """
    Отрисовывает все элементы на экране, на основе входных данных
    """
    fill_screen(tft)

    tft.png("leaf.png", 10, 44)
    tft.write(manrope_extrabold_72, str(co2), 103, 32, WHITE, TRANSPARENT)
    tft.write(manrope_medium_22, "ppm", 234, 63, LIGHT_GREY, TRANSPARENT)

    tft.png("temperature.png", 19, 119)
    tft.write(manrope_bold_32, str(temperature), 67, 124, WHITE, TRANSPARENT)
    tft.write(manrope_medium_18, "°C", 139, 131, LIGHT_GREY, TRANSPARENT)

    tft.png("drop.png", 186, 119)
    tft.write(manrope_bold_32, str(humidity), 234, 124, WHITE, TRANSPARENT)
    tft.write(manrope_medium_18, "%", 279, 131, LIGHT_GREY, TRANSPARENT)

    tft.hline(10, 110, 300, GRAY)
    tft.vline(170, 119, 42, GRAY)

    tft.png("full.png", 230, 4)
    tft.write(manrope_semibold_16, "85%", 276, 4, LIGHT_GREY, TRANSPARENT)

import s3lcd

from ui.data.fonts import (
    manrope_bold_32,
    manrope_extrabold_72,
    manrope_medium_18,
    manrope_medium_22,
    manrope_semibold_16,
)

BLACK = s3lcd.color565(10, 10, 10)
WHITE = s3lcd.color565(255, 255, 255)
LIGHT_GREY = s3lcd.color565(214, 214, 214)
GRAY = s3lcd.color565(61, 61, 61)
TRANSPARENT = s3lcd.TRANSPARENT


def fill_screen(tft):
    """Заливает экран черным"""
    tft.fill(BLACK)


def draw_ui(tft, co2, temperature, humidity, battery_lvl):
    """
    Отрисовывает все элементы на экране, на основе входных данных
    """
    fill_screen(tft)

    if co2 <= 1000:
        CO2_LVL_COLOR = s3lcd.color565(11, 218, 81)
    elif co2 > 1000 and co2 <= 1200:
        CO2_LVL_COLOR = s3lcd.color565(255, 222, 33)
    elif co2 > 1200 and co2 <= 1400:
        CO2_LVL_COLOR = s3lcd.color565(255, 165, 0)
    else:
        CO2_LVL_COLOR = s3lcd.color565(255, 44, 44)

    CO2_TEXT_START = int((320 - tft.write_len(manrope_extrabold_72, str(co2))) / 2)

    tft.png("/ui/data/icons/leaf.png", 10, 44)
    tft.write(manrope_extrabold_72, str(co2), CO2_TEXT_START, 32, CO2_LVL_COLOR, TRANSPARENT)
    tft.write(manrope_medium_22, "ppm", 254, 63, LIGHT_GREY, TRANSPARENT)

    tft.png("/ui/data/icons/temperature.png", 19, 119)
    tft.write(manrope_bold_32, f"{temperature:.1f}", 67, 124, WHITE, TRANSPARENT)
    tft.write(manrope_medium_18, "°C", 139, 131, LIGHT_GREY, TRANSPARENT)

    tft.png("/ui/data/icons/drop.png", 186, 119)
    tft.write(manrope_bold_32, str(humidity), 234, 124, WHITE, TRANSPARENT)
    tft.write(manrope_medium_18, "%", 279, 131, LIGHT_GREY, TRANSPARENT)

    tft.hline(10, 110, 300, GRAY)
    tft.vline(170, 119, 42, GRAY)

    if battery_lvl <= 20:
        tft.png("/ui/data/icons/low.png", 230, 4)
    elif battery_lvl < 70:
        tft.png("/ui/data/icons/mid.png", 230, 4)
    else:
        tft.png("/ui/data/icons/full.png", 230, 4)

    tft.write(manrope_semibold_16, f"{battery_lvl}%", 276, 4, LIGHT_GREY, TRANSPARENT)

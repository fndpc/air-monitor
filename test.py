import s3lcd
import manrope_extrabold_72
import manrope_medium_22
import manrope_bold_32
import manrope_medium_18


def draw_co2(tft):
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

tft.show()
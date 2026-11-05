
import math
import s3lcd
import chango_16


def draw_arc(tft, cx, cy, radius, start_angle, end_angle, color):
    angle = start_angle
    step = -4

    x1 = int(cx + math.cos(math.radians(angle)) * radius)
    y1 = int(cy - math.sin(math.radians(angle)) * radius)

    while angle + step > end_angle:
        angle += step
        x2 = int(cx + math.cos(math.radians(angle)) * radius)
        y2 = int(cy - math.sin(math.radians(angle)) * radius)

        tft.line(x1, y1, x2, y2, color)
        x1, y1 = x2, y2

    x2 = int(cx + math.cos(math.radians(end_angle)) * radius)
    y2 = int(cy - math.sin(math.radians(end_angle)) * radius)
    tft.line(x1, y1, x2, y2, color)


def draw_co2(tft, value):
    BLACK = s3lcd.BLACK
    WHITE = s3lcd.WHITE
    GREEN = s3lcd.GREEN
    RED = s3lcd.RED
    GRAY = s3lcd.color565(55, 55, 55)

    good = value <= 1000
    active_color = GREEN if good else RED

    tft.fill(BLACK)

    # Header
    tft.write(chango_16, "CO2 MONITOR", 10, 7, WHITE, BLACK)
    tft.line(10, 27, 310, 27, GRAY)

    # Gauge
    cx = 160
    cy = 128
    radius = 91

    displayed = max(400, min(value, 2000))
    fraction = (displayed - 400) / 1600
    current_angle = 180 - fraction * 180

    draw_arc(tft, cx, cy, radius, 180, 0, GRAY)
    draw_arc(tft, cx, cy, radius, 180, current_angle, active_color)

    # Scale marks
    for i in range(9):
        angle = math.radians(180 - i * 22.5)

        x1 = int(cx + math.cos(angle) * 79)
        y1 = int(cy - math.sin(angle) * 79)
        x2 = int(cx + math.cos(angle) * 88)
        y2 = int(cy - math.sin(angle) * 88)

        tft.line(x1, y1, x2, y2, WHITE)

    # Main value
    text = str(value)
    text_width = tft.write_len(chango_16, text)

    tft.write(
        chango_16,
        text,
        (320 - text_width) // 2,
        67,
        active_color,
        BLACK
    )

    # Units
    tft.write(chango_16, "ppm", 144, 89, WHITE, BLACK)

    # Status
    status = "GOOD" if good else "HIGH"
    status_width = tft.write_len(chango_16, status)

    tft.write(
        chango_16,
        status,
        (320 - status_width) // 2,
        145,
        active_color,
        BLACK
    )

    tft.show()

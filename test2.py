
import s3lcd
import micropython

from machine import Pin, Timer, I2C, ADC, freq
from time import ticks_ms, ticks_diff, sleep_ms

import manrope_extrabold_72
import manrope_medium_22
import manrope_bold_32
import manrope_medium_18
import manrope_semibold_16


# -------------------------
# Инициализация дисплея
# -------------------------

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
    bus, 170, 320,
    inversion_mode=True,
    color_space=s3lcd.RGB,
    reset=5,
    rotation=1,
    options=0,
)

tft.init()


# -------------------------
# Цвета
# -------------------------

BLACK = s3lcd.color565(10, 10, 10)
WHITE = s3lcd.color565(255, 255, 255)
LIGHT_GREY = s3lcd.color565(214, 214, 214)
GRAY = s3lcd.color565(61, 61, 61)
TRANSPARENT = s3lcd.TRANSPARENT

# -------------------------
# Измерение аккумулятора
# -------------------------

battery_adc = ADC(Pin(4))
battery_adc.atten(ADC.ATTN_11DB)


def read_battery_percent():

    # GPIO4 измеряет примерно половину напряжения батареи
    voltage = battery_adc.read_uv() / 1000000 * 2

    # Перевод напряжения в примерный процент
    percent = int((voltage - 3.3) / (4.2 - 3.3) * 100)

    # Ограничиваем значение диапазоном 0–100
    percent = max(0, min(100, percent))

    print(
        "Battery voltage:",
        round(voltage, 2),
        "V | Battery:",
        percent,
        "%"
    )

    return percent

# -------------------------
# Датчик SCD40
# -------------------------

i2c = I2C(
    0,
    sda=Pin(43),
    scl=Pin(44),
    freq=100000
)

print("I2C:", i2c.scan())

SENSOR_ADDRESS = 0x62


def crc8(data):
    crc = 0xFF

    for byte in data:
        crc ^= byte

        for _ in range(8):
            if crc & 0x80:
                crc = ((crc << 1) ^ 0x31) & 0xFF
            else:
                crc = (crc << 1) & 0xFF

    return crc


def read_sensor():
    # Команда чтения измерений SCD40
    i2c.writeto(SENSOR_ADDRESS, b"\xEC\x05")
    sleep_ms(1)

    data = i2c.readfrom(SENSOR_ADDRESS, 9)

    # Проверка CRC всех трех значений
    if crc8(data[0:2]) != data[2]:
        raise ValueError("CO2 CRC error")

    if crc8(data[3:5]) != data[5]:
        raise ValueError("Temperature CRC error")

    if crc8(data[6:8]) != data[8]:
        raise ValueError("Humidity CRC error")

    co2 = (data[0] << 8) | data[1]

    raw_temp = (data[3] << 8) | data[4]
    temperature = -45 + 175 * raw_temp / 65535

    raw_humidity = (data[6] << 8) | data[7]
    humidity = 100 * raw_humidity / 65535

    return co2, temperature, humidity


# -------------------------
# Отрисовка интерфейса
# -------------------------

def draw_ui(co2, temperature, humidity, battery_lvl):

    tft.fill(BLACK)

    tft.png("leaf.png", 10, 44)
    tft.write(
        manrope_extrabold_72,
        str(co2),
        103, 32,
        WHITE, TRANSPARENT
    )
    tft.write(
        manrope_medium_22,
        "ppm",
        234, 63,
        LIGHT_GREY, TRANSPARENT
    )

    tft.png("temperature.png", 19, 119)
    tft.write(
        manrope_bold_32,
        "{:.1f}".format(temperature),
        67, 124,
        WHITE, TRANSPARENT
    )
    tft.write(
        manrope_medium_18,
        "C",
        139, 131,
        LIGHT_GREY, TRANSPARENT
    )

    tft.png("drop.png", 186, 119)
    tft.write(
        manrope_bold_32,
        "{:.1f}".format(humidity),
        234, 124,
        WHITE, TRANSPARENT
    )
    tft.write(
        manrope_medium_18,
        "%",
        279, 131,
        LIGHT_GREY, TRANSPARENT
    )

    tft.hline(10, 110, 300, GRAY)
    tft.vline(170, 119, 42, GRAY)

    if battery_lvl <= 20:
        tft.png("low.png", 230, 4)
    elif battery_lvl < 70:
        tft.png("mid.png", 230, 4)
    else:
        tft.png("full.png", 230, 4)

    tft.write(
        manrope_semibold_16,
        "{}%".format(battery_lvl),
        276, 4,
        LIGHT_GREY, TRANSPARENT
    )

    tft.show()


# -------------------------
# Обновление показаний
# -------------------------

def update_screen(arg=0):

    try:
        co2, temperature, humidity = read_sensor()

        print(
            "CO2:", co2,
            "Temperature:", round(temperature, 1),
            "Humidity:", round(humidity, 1)
        )

        # Временно условное значение
        battery_lvl = read_battery_percent()

        draw_ui(
            co2,
            temperature,
            humidity,
            battery_lvl
        )

    except Exception as error:
        print("Sensor/display error:", error)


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
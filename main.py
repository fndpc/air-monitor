
from machine import Pin
from time import sleep_ms, ticks_diff, ticks_ms, ticks_add

from hardware.air_sensor import Sensor
from hardware.battery import Battery
from hardware.display import Display

battery = Battery()
sensor = Sensor()
display = Display()

# Кнопка GPIO14: нажата = 0
button = Pin(14, Pin.IN, Pin.PULL_UP)

sensor.start_measurement()

SENSOR_CHECK_INTERVAL = 2000
BATTERY_UPDATE_INTERVAL = 30000

SCREEN_TIMEOUT = 10000
CO2_LIMIT = 1000

last_sensor_check = ticks_ms()
last_battery_update = ticks_ms()

last_battery_level = battery.charge
last_measurement = (0, 0, 0)

# До первого нажатия экран выключен,
# если CO2 не превышает порог
screen_until = ticks_ms()

last_button_state = button.value()
last_button_press = ticks_ms()

co2_was_high = True

def update_screen():
    global last_battery_level
    global last_battery_update
    global last_measurement
    global screen_until
    global co2_was_high

    now = ticks_ms()

    if ticks_diff(now, last_battery_update) >= BATTERY_UPDATE_INTERVAL:
        last_battery_level = battery.charge
        last_battery_update = now

    try:
        data = sensor.read_measurement()

    except (OSError, ValueError):
        data = last_measurement

    else:
        if data is None:
            return

        last_measurement = data

    co2, temperature, humidity = data

    # CO2 превысил норму
    if co2 > CO2_LIMIT:
        co2_was_high = True

    # CO2 вернулся в норму после превышения
    elif co2_was_high:
        screen_until = ticks_add(now, 2000)
        co2_was_high = False

    display.show_info(
        co2,
        temperature,
        humidity,
        last_battery_level
    )

while True:
    now = ticks_ms()

    # Проверка кнопки
    button_state = button.value()

    if (
        button_state == 0
        and last_button_state == 1
        and ticks_diff(now, last_button_press) >= 250
    ):
        screen_until = ticks_add(now, SCREEN_TIMEOUT)
        last_button_press = now

    last_button_state = button_state

    # Периодическое чтение датчика и обновление экрана
    if ticks_diff(now, last_sensor_check) >= SENSOR_CHECK_INTERVAL:
        update_screen()
        last_sensor_check = now

    # Определяем, должен ли экран быть включён
    co2 = last_measurement[0]

    alarm_active = co2 > CO2_LIMIT
    button_active = ticks_diff(screen_until, now) > 0

    display.set_backlight(alarm_active or button_active)

    sleep_ms(50)
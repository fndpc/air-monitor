from time import sleep_ms, ticks_diff, ticks_ms

from hardware.air_sensor import Sensor
from hardware.battery import Battery
from hardware.display import Display

battery = Battery()
sensor = Sensor()
display = Display()

# Отправка сигнала старта сбора данных
sensor.start_measurement()


SENSOR_CHECK_INTERVAL = 2000
BATTERY_UPDATE_INTERVAL = 30000

last_sensor_check = ticks_ms()
last_battery_update = ticks_ms()
last_battery_level = battery.charge
last_measurement = (0, 0, 0)


def update_screen():
    global last_battery_level, last_battery_update, last_measurement

    if ticks_diff(ticks_ms(), last_battery_update) >= BATTERY_UPDATE_INTERVAL:
        last_battery_level = battery.charge
        last_battery_update = ticks_ms()

    try:
        # Получаем данные, только если датчик готов
        data = sensor.read_measurement()
    except (OSError, ValueError):
        # При ошибке I2C или CRC продолжаем показывать прошлые данные.
        data = last_measurement
    else:
        if data is None:
            return

        last_measurement = data

    co2, temperature, humidity = data

    display.show_info(co2, temperature, humidity, last_battery_level)
    display.set_backlight(co2 > 1000)


while True:
    now = ticks_ms()

    if ticks_diff(now, last_sensor_check) >= SENSOR_CHECK_INTERVAL:
        update_screen()
        last_sensor_check = now

    sleep_ms(50)

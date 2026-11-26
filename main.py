from time import sleep_ms, ticks_ms, ticks_diff

from hardware.battery import Battery
from hardware.air_sensor import Sensor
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

def update_screen():
    battery_lvl = battery.charge

    # Получаем данные, только если датчик готов
    data = sensor.read_measurement()

    if data is None:
        return

    co2, temperature, humidity = data

    # Обновляем заряд батареи отдельно
    if ticks_diff(ticks_ms(), last_battery_update) >= BATTERY_UPDATE_INTERVAL:
        battery_lvl = battery.charge
        last_battery_update = ticks_ms()

    display.show_info(
        co2,
        temperature,
        humidity,
        battery_lvl
    )


while True:
    now = ticks_ms()

    if ticks_diff(now, last_sensor_check) >= SENSOR_CHECK_INTERVAL:
        update_screen()
        last_sensor_check = now

    sleep_ms(50)
from machine import I2C, Pin
from time import sleep_ms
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
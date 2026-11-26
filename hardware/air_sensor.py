from machine import I2C, Pin
from time import sleep_ms


class Sensor:
    def __init__(self):
        self._address = 0x62
        self._i2c = I2C(
            0,
            sda=Pin(43),
            scl=Pin(44),
            freq=100000
        )

    @staticmethod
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
        return crc

    def read_sensor(self):
        # Команда чтения измерений SCD40
        self._i2c.writeto(self._address, b"\xEC\x05")
        sleep_ms(1)
        data = self._i2c.readfrom(self._address, 9)

        if len(data) < 9:
            raise ValueError("Not enough data received from sensor")

        # Проверка CRC всех трех значений
        if self.crc8(data[0:2]) != data[2]:
            raise ValueError("CO2 CRC error")

        if self.crc8(data[3:5]) != data[5]:
            raise ValueError("Temperature CRC error")

        if self.crc8(data[6:8]) != data[8]:
            raise ValueError("Humidity CRC error")
            raise ValueError("Humidity CRC error")

        co2 = (data[0] << 8) | data[1]

        raw_temp = (data[3] << 8) | data[4]
        temperature = -45 + 175 * raw_temp / 65535

        raw_humidity = (data[6] << 8) | data[7]
        humidity = 100 * raw_humidity / 65535

        return co2, temperature, humidity
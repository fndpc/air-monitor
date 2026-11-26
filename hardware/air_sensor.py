from time import sleep_ms

from machine import I2C, Pin


class Sensor:
    def __init__(self):
        self._address = 0x62
        self._i2c = I2C(0, sda=Pin(43), scl=Pin(44), freq=100000)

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

    def start_measurement(self):
        sleep_ms(1000)

        try:
            self._i2c.writeto(self._address, b"\x3F\x86")
            sleep_ms(500)
        except OSError:
            # Датчик мог уже находиться в режиме ожидания
            pass

        self._i2c.writeto(self._address, b"\x21\xAC")

    def read_measurement(self):
        # Запрашиваем статус готовности данных
        self._i2c.writeto(self._address, b"\xe4\xb8")
        sleep_ms(1)

        status_data = self._i2c.readfrom(self._address, 3)

        # Проверяем CRC статуса
        if self.crc8(status_data[0:2]) != status_data[2]:
            raise ValueError("Data ready status CRC error")

        status = (status_data[0] << 8) | status_data[1]

        # Проверяем младшие 11 бит
        if (status & 0x07FF) == 0:
            return None

        # Данные готовы — читаем измерения
        self._i2c.writeto(self._address, b"\xec\x05")
        sleep_ms(1)

        data = self._i2c.readfrom(self._address, 9)

        # Проверяем CRC всех трех значений
        if self.crc8(data[0:2]) != data[2]:
            raise ValueError("CO2 CRC error")

        if self.crc8(data[3:5]) != data[5]:
            raise ValueError("Temperature CRC error")

        if self.crc8(data[6:8]) != data[8]:
            raise ValueError("Humidity CRC error")

        co2 = (data[0] << 8) | data[1]

        raw_temp = (data[3] << 8) | data[4]
        temperature = -45 + 175 * raw_temp / 65535

        raw_humidity = (data[6] << 8) | data[7]
        humidity = int(100 * raw_humidity / 65535)

        return co2, temperature, humidity

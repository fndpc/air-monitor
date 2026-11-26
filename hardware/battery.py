from machine import ADC, Pin


class Battery():
    def __init__(self):
        self._battery_adc = ADC(Pin(4))
        self._battery_adc.atten(ADC.ATTN_11DB)

    @property
    def charge(self):
        """Заряд батареи"""
        voltage = self._battery_adc.read_uv() / 1000000 * 2
        # Перевод напряжения в примерный процент
        percent = int((voltage - 3.3) / (4.2 - 3.3) * 100)
        # Ограничиваем значение диапазоном 0–100
        percent = max(0, min(100, percent))
        return percent


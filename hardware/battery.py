from machine import ADC, Pin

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
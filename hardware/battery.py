from machine import ADC, Pin

battery_adc = ADC(Pin(4), atten=ADC.ATTN_11DB)

raw = battery_adc.read_u16()
voltage = battery_adc.read_uv() / 1_000_000

print("ADC raw:", raw)
print("ADC voltage:", voltage, "V")
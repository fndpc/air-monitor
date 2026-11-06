from machine import Pin, freq
import s3lcd
import chango_16

freq(240_000_000)

Pin(15, Pin.OUT).value(1)
Pin(9, Pin.OUT).value(1)
Pin(38, Pin.OUT).value(1)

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
    bus,
    170,
    320,
    inversion_mode=True,
    color_space=s3lcd.RGB,
    reset=5,
    rotation=1,
    options=0,
)

tft.init()
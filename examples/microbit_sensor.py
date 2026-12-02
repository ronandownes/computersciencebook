"""For a micro:bit with a suitable low-voltage analogue sensor on pin 0.
Run in the micro:bit Python editor, not in desktop Python.
"""
from microbit import button_a, display, pin0, sleep

readings = []
while True:
    reading = pin0.read_analog()
    readings.append(reading)
    if len(readings) > 60:
        readings.pop(0)
    enabled = button_a.is_pressed()
    brightness = 9 if enabled and reading >= 600 else 0
    display.set_pixel(2, 2, brightness)
    sleep(1000)

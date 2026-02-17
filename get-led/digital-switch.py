import time 
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)

led = 17
button = 13

GPIO.setup(led, GPIO.OUT)
GPIO.setup(button, GPIO.IN)

state = False
GPIO.output(led, state)

try:
    while True:
        if GPIO.input(button):
            state = not state
            GPIO.output(led, state)
            time.sleep(0.2)
except KeyboardInterrupt:
    GPIO.cleanup()
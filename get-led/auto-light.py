import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BCM)
GPIO.setwarnings(False)

led = 17
phototransistor = 6

GPIO.setup(led, GPIO.OUT)
GPIO.setup(phototransistor, GPIO.IN)

try:
    while True:
        GPIO.output(led, not GPIO.input(phototransistor))
except KeyboardInterrupt:
    GPIO.cleanup()
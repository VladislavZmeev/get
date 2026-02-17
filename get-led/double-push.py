import RPi.GPIO as GPIO
import time

GPIO.setmode(GPIO.BCM)

leds = [16, 12, 25, 17, 27, 23, 22, 24]

up = 13
down = 19

GPIO.setup(leds, GPIO.OUT)

GPIO.setup(up, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(down, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

GPIO.output(leds, 0)

num = 0
max_num = 255
sleep_time = 0.2

def dec2bin(value):
    return [int(bit) for bit in bin(value)[2:].zfill(8)]

try:
    while True:
        up_pressed = GPIO.input(up)
        down_pressed = GPIO.input(down)
        
        if up_pressed and down_pressed:
            num = max_num
            print(f"Максимум! Число: {num}, Двоичное: {dec2bin(num)}")
            GPIO.output(leds, dec2bin(num))
            time.sleep(sleep_time)
        
        elif up_pressed:
            num += 1
            if num > max_num:
                num = 0
            print(f"Число: {num}, Двоичное: {dec2bin(num)}")
            GPIO.output(leds, dec2bin(num))
            time.sleep(sleep_time)
        
        elif down_pressed:
            num -= 1
            if num < 0:
                num = max_num
            print(f"Число: {num}, Двоичное: {dec2bin(num)}")
            GPIO.output(leds, dec2bin(num))
            time.sleep(sleep_time)
            
except KeyboardInterrupt:
    print("\nПрограмма остановлена")
    GPIO.cleanup()
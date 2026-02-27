from sense_hat import SenseHat
from datetime import datetime
from time import sleep

s = SenseHat()

p = (255, 0, 0)
b = (0, 0, 255)

def bin_led(szam, o):
    y = 7
    while szam > 0 and y >= 0:
        if szam % 2 == 1:
            s.set_pixel(o, y, p)
        else:
            s.set_pixel(o, y, (0, 0, 0))
        if szam % 6 == 2:
             s.set_pixel(o, y, (0, 255, 0))

        szam = szam // 2
        y -= 1

while True:
    s.clear()
    
    s.set_pixel(2, 3, b)
    s.set_pixel(2, 5, b)
    s.set_pixel(5, 3, b)
    s.set_pixel(5, 5, b)

    most = datetime.now()
    hour = most.hour
    minute = most.minute
    second = most.second

    bin_led(hour, 0)
    bin_led(hour, 1)
    bin_led(minute, 3)
    bin_led(minute, 4)
    bin_led(second, 6)
    bin_led(second, 7)

    sleep(1)


    


from sense_hat import SenseHat
sense = Sensehat ()
sense.clear ()

color = (0,212,255)

for x in range (-3, 5) :
        y = x
        led_x = + 3
        led_y = y + 3
        
        if 0 <= led_x <= 7 and 0 <= led_y <= 7:
                sense.set_pixel(led_x, led_y, color)
from openpibo.device import DeviceByPiBrain
from openpibo.oled import OledByPiBrain
import time

device = DeviceByPiBrain()
oled   = OledByPiBrain()

def show_led(r, g, b, message):
    device.led_on(r, g, b)
    oled.clear()
    oled.draw_text((10, 10), message)
    oled.show()

show_led(255, 0, 0, "빨간불!")
time.sleep(1) 
show_led(0, 255, 0, "초록불!")
time.sleep(1) 
show_led(0, 0, 255, "파란불!")
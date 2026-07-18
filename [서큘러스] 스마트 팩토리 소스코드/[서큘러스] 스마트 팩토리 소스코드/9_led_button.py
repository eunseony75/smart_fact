from openpibo.device import DeviceByPiBrain
from openpibo.oled import OledByPiBrain

device = DeviceByPiBrain()
oled = OledByPiBrain()

while True:
    button = device.get_button(1)
    
    if button == 'on':
        device.led_on(255, 0, 0)        # LED 빨간색
        oled.clear()
        oled.draw_text((10, 10), '버튼 눌림!')
        oled.show()
    else:
        device.led_off()
        oled.clear()
        oled.draw_text((10, 10), '대기 중...')
        oled.show()
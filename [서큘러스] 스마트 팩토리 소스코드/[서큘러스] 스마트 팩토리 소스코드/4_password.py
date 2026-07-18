from openpibo.device import DeviceByPiBrain
from openpibo.oled import OledByPiBrain

device = DeviceByPiBrain()
oled   = OledByPiBrain()

password = "1234"
input_pw = input("비밀번호를 입력하세요: ")

oled.set_font(size=30)  # 폰트 크기 설정

oled.clear()
if input_pw == password:
    device.led_on(0, 255, 0)
    oled.draw_text((10, 10), "접근 허용!")
else:
    device.led_on(255, 0, 0)
    oled.draw_text((10, 10), "접근 거부!")
oled.show()
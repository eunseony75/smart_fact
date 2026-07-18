from openpibo.device import DeviceByPiBrain
import time

device = DeviceByPiBrain()

# 빨강 -> 초록 -> 파랑 -> 노랑 순서로 LED 켜기
for i in range(4):
    if i == 0:
        device.led_on(255, 0, 0)    # 빨강
    elif i == 1:
        device.led_on(0, 255, 0)    # 초록
    elif i == 2:
        device.led_on(0, 0, 255)    # 파랑
    elif i == 3:
        device.led_on(255, 255, 0)  # 노랑
    time.sleep(1)   # 1초 대기

device.led_off()
print("완료!")
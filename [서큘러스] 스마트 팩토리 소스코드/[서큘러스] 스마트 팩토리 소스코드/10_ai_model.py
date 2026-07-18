from openpibo.vision_classify import CustomClassifier
from openpibo.device import DeviceByPiBrain
from openpibo.oled import OledByPiBrain
from openpibo.vision_camera import Camera
import time

device = DeviceByPiBrain()
oled = OledByPiBrain()
camera = Camera()

cf = CustomClassifier()
cf.load('model.keras', 'labels.txt')

while True:
    img = camera.read()
    label, raw = cf.predict(img)

    oled.clear()
    oled.draw_text((20, 20), f"결과: {label}")
    oled.show()

    if label == "정상":
        device.led_on(0, 255, 0)
    elif label == "불량":
        device.led_on(255, 0, 0)
    else:  # background
        device.led_off()

    time.sleep(1)
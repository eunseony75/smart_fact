# Oled 대신 OledByPiBrain을 불러옵니다.
from openpibo.oled import OledByPiBrain

# 객체 생성
oled = OledByPiBrain()
oled.clear()

# 이미지 그리기 (이 클래스는 더 다양한 이미지를 지원합니다)
oled.draw_image('/home/pi/openpibo-files/image/animal/cat.jpg') 

oled.show()
from openpibo.oled import OledByPiBrain

oled = OledByPiBrain()

name   = "홍길동"
school = "브레인고등학교"
hobby  = "모터돌리기"

oled.set_font(size=20)  # 폰트 크기 설정

oled.clear()
oled.draw_text((10,  10), f"이름: {name}")
oled.draw_text((10,  80), f"학교: {school}")
oled.draw_text((10, 150), f"취미: {hobby}")
oled.show()
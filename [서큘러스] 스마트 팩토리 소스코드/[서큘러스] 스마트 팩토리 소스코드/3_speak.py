from openpibo.speech import Speech
from openpibo.audio import Audio

speech = Speech()
audio  = Audio()

# [INPUT]
print("=== 파이브레인 말하기 프로그램 ===")
print("===== 대사를 입력해 보세요 =====")
text = input()

# [PROCESS]
speech.tts(text, '/home/pi/output.mp3')

# [OUTPUT]
audio.play('/home/pi/output.mp3', background=False)
print("완료!")


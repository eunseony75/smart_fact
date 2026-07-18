import time
from openpibo.usb_uart import UsbUart

uu = UsbUart()

def pose(command, sleep_time):
    packet = "#" + command + "!"
    print(f"\n[포즈 제어] 명령어 전송: {packet}")
    uu.write(packet)
    if sleep_time > 0:
        time.sleep(sleep_time)

def main():
    try:
        print("로봇팔에 연결하는 중...")
        uu.connect(devname='/dev/ttyUSB0', baudrate=9600, timeout=1)
        print("연결 성공!")
        print("-------------------------------------------------")
    except Exception as e:
        print(f"로봇팔 연결에 실패했습니다: {e}")
        return

    try:
        # ★ [핵심 보완] 시작하자마자 모터 자체 속도를 아주 느리게 제한하는 패킷 전송
        # 펌웨어 프로토콜에 따라 s:속도(0~255 또는 0~100) 형태로 모터 튀는 현상을 방지합니다.
        print("[안전장치] 로봇팔 서보모터 구동 속도를 최소로 제한합니다.")
        uu.write("#s:10!") # 모터 가속도 및 속도 제한 명령 (컨트롤러 사정에 따라 값 조절 가능)
        time.sleep(0.5)

        # 1. 속도가 제한된 상태에서 첫 기본 자세로 이동 (이제 팍! 튀지 않고 스무스하게 움직입니다)
        print("[1단계] 기본 홈 자세로 천천히 진입합니다...")
        pose("m:90,90,90,0", 5)
        
        # 2. 첫 자세에 안착했다면, 정상적인 시퀀스 속도를 위해 속도 제한을 풀어주거나 적정값으로 변경
        # uu.write("#s:80!") # 필요시 주석 해제하여 본래 속도로 복구
        
        # [2단계] 타겟 위치 접근
        pose("m:90,167,164,0", 3)
        
        # [3단계] 움켜쥐기 (그리퍼 72)
        pose("m:90,167,164,72", 4)
        
        # [4단계] 들어 올리기
        pose("m:90,105,96,72", 5)
        
        # [5단계] 베이스 회전 이동 (옆으로)
        pose("m:17,167,163,72", 2)
        
        # [6단계] 물건 놓기 (그리퍼 0)
        pose("m:17,167,163,0", 3)
        
        # [7단계] 다시 홈 자세로 복귀
        pose("m:90,90,90,0", 4)
        
        print("\n-------------------------------------------------")
        print("모든 이동 시퀀스가 안전하게 완료되었습니다!")

    except KeyboardInterrupt:
        print("\n사용자에 의해 시퀀스가 중단되었습니다.")
    finally:
        uu.close()
        print("로봇팔 연결을 안전하게 해제했습니다.")

if __name__ == "__main__":
    main()
import time
from openpibo.usb_uart import UsbUart

# 로봇팔 제어를 위한 전역 UsbUart 객체 생성
uu = UsbUart()

def pose(command):
    """
    명령어 하나를 받아 로봇팔로 전송하고 5초간 대기하는 함수
    :param command: 'm:Base,Link1,Link2,Gripper' 형태의 문자열 명령
    """
    # 반드시 '#'과 '!'로 감싸서 패킷 생성
    packet = "#" + command + "!"
    print(f"\n[포즈 제어] 명령어 전송: {packet}")
    
    # 로봇팔로 명령 전송
    uu.write(packet)
    
    # 다음 동작으로 넘어가기 전까지 5초간 대기 (잡기 전 대기 시간 보장)
    print("로봇팔이 이동 중입니다. 5초간 대기합니다...")
    time.sleep(5)
    print("이동 및 대기 완료.")

def main():
    # 1. 로봇팔 연결 (/dev/ttyUSB0, 9600 bps)
    try:
        print("로봇팔에 연결하는 중...")
        uu.connect(devname='/dev/ttyUSB0', baudrate=9600, timeout=1)
        print("연결 성공! 포즈 시퀀스를 시작합니다.")
        print("-------------------------------------------------")
    except Exception as e:
        print(f"로봇팔 연결에 실패했습니다: {e}")
        return

    # 2. 요청하신 시퀀스를 순서대로 실행
    try:
        # [1단계] 홈 자세로 이동 후 5초 대기
        pose("m:90,90,90,90")
        
        # [2단계] 집기 자세로 이동 후 5초 대기 (★ 다음 잡기 동작 전까지 5초의 시간을 확보합니다)
        pose("m:0,30,20,90")
        
        # [3단계] 잡기 동작 실행 후 5초 대기
        pose("m:90,30,20,90")
        
        print("\n-------------------------------------------------")
        print("지정된 모든 포즈 동작이 완료되었습니다.")

    except KeyboardInterrupt:
        print("\n사용자에 의해 시퀀스가 중단되었습니다.")
        
    finally:
        # 3. 통신 종료 (안전하게 연결 닫기)
        uu.close()
        print("로봇팔 연결을 안전하게 해제했습니다.")

if __name__ == "__main__":
    main()
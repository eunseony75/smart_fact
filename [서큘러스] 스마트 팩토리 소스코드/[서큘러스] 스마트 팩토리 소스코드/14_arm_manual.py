import time
from openpibo.usb_uart import UsbUart

def main():
    # 1. UsbUart 객체 생성
    uu = UsbUart()
    
    # 2. 로봇팔 연결 (/dev/ttyUSB0, 9600 bps)
    try:
        print("로봇팔에 연결하는 중...")
        uu.connect(devname='/dev/ttyUSB0', baudrate=9600, timeout=1)
        print("연결 성공!")
        print("-------------------------------------------------")
        print("이동 명령 형식 예시 (Base, Link1, Link2, Gripper)")
        print("  - 홈 자세: m:90,90,90,90")
        print("  - 그리퍼 열기: m:0,90,90,90")
        print("  - 그리퍼 잡기: m:180,90,90,90")
        print("  - 종료하려면 'exit'를 입력하세요.")
        print("-------------------------------------------------")
        
    except Exception as e:
        print(f"로봇팔 연결에 실패했습니다: {e}")
        print("포트 경로('/dev/ttyUSB0')나 케이블 연결을 확인해 주세요.")
        return

    # 3. 실시간 명령 입력 루프
    try:
        while True:
            # 사용자로부터 명령 입력받기
            user_input = input("\n[명령 입력] -> ").strip()
            
            # 종료 조건 체크
            if user_input.lower() == 'exit':
                print("프로그램을 종료합니다.")
                break
            
            # 입력값이 비어있는 경우 무시
            if not user_input:
                continue
                
            # 4. 명령어 패킷 생성 (반드시 '#'과 '!'로 감싸야 함)
            packet = "#" + user_input + "!"
            print(f"전송 패킷: {packet}")
            
            # 5. 로봇팔로 명령 전송
            uu.write(packet)
            print("명령을 전송했습니다. 로봇팔이 움직이는 동안 3초간 대기합니다...")
            
            # 6. 동작 완료 대기
            time.sleep(3)
            print("대기 완료. 다음 명령을 입력할 수 있습니다.")

    except KeyboardInterrupt:
        print("\n사용자에 의해 프로그램이 중단되었습니다.")
        
    finally:
        # 7. 통신 종료 (안전하게 연결 닫기)
        uu.close()
        print("로봇팔 연결을 안전하게 해제했습니다.")

if __name__ == "__main__":
    main()
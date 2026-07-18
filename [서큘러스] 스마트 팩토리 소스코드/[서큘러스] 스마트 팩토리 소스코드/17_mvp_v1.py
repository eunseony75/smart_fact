import time
from openpibo.vision_camera import Camera
from openpibo.vision_detect import Detect
from openpibo.usb_uart import UsbUart

# 로봇팔 제어를 위한 전역 UsbUart 객체 생성
uu = UsbUart()

def pose(command, sleep_time):
    """
    명령어 하나를 받아 로봇팔로 전송하고 지정된 시간만큼 대기하는 함수
    """
    packet = "#" + command + "!"
    print(f"[로봇팔 제어] 전송: {packet}")
    uu.write(packet)
    if sleep_time > 0:
        time.sleep(sleep_time)

def grab_sequence():
    """
    서큘러스 님이 검증하신 실제 물건 집기, 이동 및 복귀 시퀀스
    """
    print("\n=== [시작] 마커 조건 충족: grab_sequence를 가동합니다 ===")
    
    # [1단계] 기본 홈 자세로 천천히 진입
    pose("m:90,90,90,0", 5)
    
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
    
    # [7단계] 다시 홈 자세로 복귀하며 마무리
    pose("m:90,90,90,0", 4)
    
    print("=== [완료] grab_sequence가 성공적으로 끝났습니다 ===\n")

def main():
    # 1. 카메라 및 탐지 객체 초기화
    camera = Camera()
    detect = Detect()
    
    # [설정] 마커 인식 조건 지정
    TARGET_MARKER_ID = 1      # 목표 마커 번호
    THRESHOLD_DISTANCE = 30.0 # 판단 기준 거리 (cm)
    MARKER_SIZE_CM = 2.5       # 실제 마커의 크기 (cm)

    # 2. 로봇팔 연결 및 초기 속도 제어
    try:
        print("로봇팔에 연결하는 중...")
        uu.connect(devname='/dev/ttyUSB0', baudrate=9600, timeout=1)
        print("로봇팔 연결 성공!")
        
        # [안전장치] 시작 시 팍 튀는 현상 방지를 위해 모터 구동 속도를 최소로 제한
        print("[안전장치] 로봇팔 서보모터 구동 속도를 최소로 제한합니다.")
        uu.write("#s:10!")
        time.sleep(0.5)
        
        print(f"설정 목표 -> 마커 ID: {TARGET_MARKER_ID}, 기준 거리: {THRESHOLD_DISTANCE}cm 미만")
        print("실시간 마커 감지를 시작합니다. 종료하려면 [Ctrl+C]를 누르세요.\n")
    except Exception as e:
        print(f"로봇팔 연결에 실패했습니다: {e}")
        return

    # 3. 실시간 마커 인식 및 조건 감시 루프
    try:
        while True:
            # 카메라로 프레임 읽기
            img = camera.read()
            if img is None:
                print("이미지를 불러오지 못했습니다. 카메라를 확인하세요.")
                time.sleep(1)
                continue
            
            # 시각화 박스가 원본 데이터를 오염시키지 않도록 복사본 생성
            vis_img = img.copy()
            
            # 순수한 원본 이미지로 마커 인식 수행
            items = detect.detect_marker(img, MARKER_SIZE_CM)
            
            is_triggered = False  # 시퀀스 가동 여부 플래그
            
            # 인식된 마커 확인
            for item in items:
                marker_id = item.get('id')
                distance = item.get('distance')
                
                if marker_id == TARGET_MARKER_ID:
                    if distance < THRESHOLD_DISTANCE:
                        print(f"\n[조건 충족] 타겟 마커(ID: {marker_id})가 {distance:.1f}cm 거리에서 감지되었습니다!")
                        
                        # 검증된 시퀀스 실행
                        grab_sequence()
                        is_triggered = True
                        break
                    else:
                        print(f"[타겟 발견] ID: {marker_id}가 접근 중입니다. (현재 거리: {distance:.1f}cm)    ", end="\r")
            
            # 시퀀스가 방금 실행되었다면 작업을 마친 마커를 치울 유예 시간을 줍니다.
            if is_triggered:
                print("안전을 위해 5초간 마커 감지를 일시 정지합니다. 이 사이에 마커를 이동시켜 주세요.")
                time.sleep(5)
                print("마커 감지를 재개합니다.\n")
                continue
            
            # 복사본 이미지에 시각화 표기 후 IDE에 출력
            detect.detect_marker_vis(vis_img, items)
            camera.imshow_to_ide(vis_img)
            
            # CPU 부하 방지용 미세 대기
            time.sleep(0.1)

    except KeyboardInterrupt:
        print("\n사용자에 의해 프로그램이 정지되었습니다.")
        
    finally:
        # 4. 통신 종료
        uu.close()
        print("로봇팔 연결을 안전하게 해제했습니다.")

if __name__ == "__main__":
    main()
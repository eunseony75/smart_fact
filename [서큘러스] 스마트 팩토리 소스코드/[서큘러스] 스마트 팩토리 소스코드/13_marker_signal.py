import time
from openpibo.vision_camera import Camera
from openpibo.vision_detect import Detect

def main():
    # 1. 카메라 및 탐지(Detect) 객체 초기화
    camera = Camera()
    detect = Detect()
    
    # [설정] 인식하고자 하는 특정 마커 번호와 마커의 실제 크기 설정
    TARGET_MARKER_ID = 1  # 우리가 정한 마커 번호 (원하는 번호로 변경 가능)
    MARKER_SIZE_CM = 10   # 실제 마커 크기(cm)
    
    print("실시간 마커 인식을 시작합니다.")
    print("프로그램을 정지하려면 단축키 [Ctrl + C]를 누르세요.\n")
    
    try:
        while True:
            # 2. 실시간 카메라 프레임 읽기
            img = camera.read()
            if img is None:
                print("이미지를 불러오지 못했습니다. 카메라 연결을 확인하세요.")
                time.sleep(1)
                continue
            
            # 3. 마커 인식 수행 (결과는 리스트 형태로 반환)
            items = detect.detect_marker(img, MARKER_SIZE_CM)
            
            # target_found: 이번 프레임에서 원하는 마커를 찾았는지 확인하는 플래그
            target_found = False
            
            # 4. 반환된 리스트를 for문으로 하나씩 확인
            for item in items:
                marker_id = item.get('id')
                distance = item.get('distance')
                
                # 조건 확인: 우리가 정한 번호(TARGET_MARKER_ID)인지 체크
                if marker_id == TARGET_MARKER_ID:
                    target_found = True # 대상 마커를 찾음
                    
                    # 거리 조건 비교 (30cm 미만 여부)
                    if distance < 30.0:
                        print(f"[타겟 감지] ID: {marker_id} / 거리: {distance:.1f}cm -> 작동 신호")
                    else:
                        print(f"[타겟 감지] ID: {marker_id} / 거리: {distance:.1f}cm -> 접근 중")
                    
                    # 원하는 마커를 처리했으므로 for문 탈출 (동일한 ID가 여러 개 없을 경우)
                    break
            
            # (선택 사항) 만약 이번 촬영에서 우리가 원하는 마커가 발견되지 않았다면 안내
            if not target_found:
                print("지정된 마커를 찾는 중입니다...", end="\r")
                
            # 화면 시각화 업데이트 (웹 IDE에서 실시간 영상 확인용)
            detect.detect_marker_vis(img, items)
            camera.imshow_to_ide(img)
            
            # CPU 과부하를 방지하기 위한 짧은 대기 시간 (약 0.1초)
            time.sleep(0.1)

    except KeyboardInterrupt:
        # 사용자가 Ctrl+C를 누르면 안전하게 루프를 종료합니다.
        print("\n사용자에 의해 마커 인식 프로그램이 정지되었습니다.")

if __name__ == "__main__":
    main()
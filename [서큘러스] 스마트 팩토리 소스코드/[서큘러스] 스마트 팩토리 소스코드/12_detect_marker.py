import time
from openpibo.vision_camera import Camera
from openpibo.vision_detect import Detect

def main():
    # 1. 카메라 및 탐지(Detect) 객체 초기화
    camera = Camera()
    detect = Detect()
    
    # [설정] 실제 가지고 계신 마커의 한 변의 크기(cm 단위)를 입력하세요.
    MARKER_SIZE_CM = 5 
    
    print("3초 후 마커 인식을 위해 사진을 촬영합니다. 마커를 카메라에 보여주세요.")
    time.sleep(3)
    
    # 2. 카메라로 사진 촬영 (이미지 데이터 가져오기)
    img = camera.read()
    
    if img is None:
        print("이미지를 불러오지 못했습니다. 카메라 연결을 확인하세요.")
        return

    print("마커 인식을 시작합니다...")
    # 3. 마커 인식 수행
    # 결과 형태: [{'id': 번호, 'center': (x,y), 'distance': cm}, ...]
    items = detect.detect_marker(img, MARKER_SIZE_CM)
    
    # 4. 인식된 결과 출력
    if not items:
        print("인식된 마커가 없습니다. 마커가 밝고 선명하게 보이지 확인해 주세요.")
    else:
        print(f"\n[마커 인식 결과 - 총 {len(items)}개 탐지]")
        for idx, item in enumerate(items, 1):
            marker_id = item.get('id')
            center = item.get('center')      # (x, y)
            distance = item.get('distance')  # cm 단위 거리
            
            print(f"{idx}. 마커 ID: {marker_id} | 중심 좌표: {center} | 거리: {distance:.2f}cm")
            
    # 5. 이미지에 마커 테두리 및 정보 표시 (원본 이미지 변형)
    detect.detect_marker_vis(img, items)
    
    # 6. 파이브레인 웹 IDE 화면에 결과 이미지 출력
    print("웹 IDE 화면에 결과를 표시합니다.")
    camera.imshow_to_ide(img)

if __name__ == "__main__":
    main()
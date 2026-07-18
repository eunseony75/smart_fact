import time
from openpibo.vision_camera import Camera
from openpibo.vision_detect import Detect

def main():
    # 1. 카메라 및 탐지(Detect) 객체 초기화
    camera = Camera()
    detect = Detect()
    
    print("YOLO11 모델을 로드 중입니다... 잠시만 기다려 주세요.")
    # 2. YOLO11 사물 인식 모델 로드
    detect.load_object_model()
    print("모델 로드 완료!")
    
    print("3초 후 사진을 촬영합니다.")
    time.sleep(3)
    
    # 3. 카메라로 사진 촬영 (이미지 데이터 가져오기)
    # camera.read()는 촬영된 이미지(Numpy Array 형태)를 반환합니다.
    img = camera.read()
    
    if img is list or img is None:
        print("이미지를 불러오지 못했습니다. 카메라 연결을 확인하세요.")
        return

    print("사물 인식을 시작합니다...")
    # 4. 사물 인식 수행
    # 결과 형태: [{'name': 이름, 'score': 0~100, 'box': (x1, y1, x2, y2)}, ...]
    items = detect.detect_object(img)
    
    # 5. 인식된 결과 출력
    if not items:
        print("인식된 사물이 없습니다.")
    else:
        print(f"\n[인식 결과 - 총 {len(items)}개 탐지]")
        for idx, item in enumerate(items, 1):
            name = item.get('name')
            score = item.get('score')
            box = item.get('box') # (x1, y1, x2, y2)
            
            print(f"{idx}. 종류: {name} | 신뢰도: {score}% | 위치(Box): {box}")
            
    # 6. 이미지에 인식 결과 박스 표시 (원본 이미지 변형)
    detect.detect_object_vis(img, items)
    
    # 7. 파이브레인 웹 IDE 화면에 결과 이미지 출력
    print("웹 IDE 화면에 결과를 표시합니다.")
    camera.imshow_to_ide(img)

if __name__ == "__main__":
    main()
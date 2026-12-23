import sys, cv2
from PyQt5.QtCore import QThread, pyqtSignal, Qt
from PyQt5.QtMultimedia import QCameraInfo
from PyQt5.QtGui import QImage


class CameraThread(QThread):
    send_image = pyqtSignal(QImage)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.running = False
        self.cap = None

    def init_capture(self):
        cameras = QCameraInfo.availableCameras()
        if not cameras:
            print("연결된 카메라 장치가 없습니다!")
            return -1

        print("=== 발견된 카메라 장치 목록 ===")
        for i, cam in enumerate(cameras):
            print(f"Index [{i}] : {cam.description()}")
        print("===============================")

        target_index = 0
        if len(cameras) > target_index:
            print(f"현재 선택된 카메라: {cameras[target_index].description()}")
            return target_index
        else:
            print("지정한 카메라 인덱스를 찾을 수 없어 기본 0번을 사용합니다.")
            return 0
        
    def run(self):
        target = self.init_capture()

        if target < 0:
            print("Error : 쓰레드 종료 - 카메라 선택 안됨")
            return

        self.cap = cv2.VideoCapture(target, cv2.CAP_DSHOW)

        if not self.cap.isOpened():
            print(f"Error: 카메라 인덱스 [{target}]를 열 수 없습니다.")
            return

        self.running = True
        print("쓰레드 Start")

        while self.running:
            if not self.process_video_frame():
                break

        if self.cap and self.cap.isOpened():
            self.cap.release()

        print("카메라 자원 해제 완료")


    def process_video_frame(self):
        ret, cv_img = self.cap.read()

        if not ret:
            print("Warning: 프레임을 읽어오지 못했습니다.")
            return False

        # BGR -> RGB 변환
        rgb_image = cv2.cvtColor(cv_img, cv2.COLOR_BGR2RGB)

        # 이미지 크기 및 채널 정보
        h, w, ch = rgb_image.shape

        # 한 줄의 바이트 수 계산
        bytes_per_line = ch * w

        # NumPy 배열을 QImage로 변환
        convert_to_qt_format = QImage(
            rgb_image.data, w, h, bytes_per_line, QImage.Format_RGB888).copy()

        # 640x480 크기에 맞게 비율을 유지하며 스케일링
        p = convert_to_qt_format.scaled(640, 480, Qt.KeepAspectRatio)

        # 변환된 이미지 전달
        self.send_image.emit(p)

        return True

    def stop(self):
        self.running = False
        self.wait()
        print("스레드 안전 종료 완료")
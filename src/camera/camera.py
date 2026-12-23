import glob
import os
import logging
import threading
import time
import cv2

logger = logging.getLogger(__name__)

def find_camera(camera_name) -> str:
    for sys_path in sorted(glob.glob('/sys/class/video4linux/video*')):
        name_file = os.path.join(sys_path, 'name')
        if os.path.exists(name_file):
            with open(name_file, 'r') as f:
                device_name = f.read().strip()

            dev_node = f"/dev/{os.path.basename(sys_path)}"
            logger.debug(f"Znaleziono kamerę: {dev_node} -> {device_name}")

            if camera_name.lower() in device_name.lower():
                cap_test = cv2.VideoCapture(dev_node, cv2.CAP_V4L2)
                if cap_test.isOpened():
                    ret, _ = cap_test.read()
                    cap_test.release()
                    if ret:
                        logger.info(f"Wybrana kamera: {dev_node} -> {device_name}")
                        return dev_node
    raise Exception(f"Nie znaleziono kamery {camera_name}")


class Camera:
    def __init__(self, camera_name_part):
        self.camera_id = find_camera(camera_name_part)
        self.camera_capture = None
        self.frame = None
        self.ready = False
        self.closed = False


    def open_camera(self, width=640, height=480, fps=30):
        self.camera_capture = cv2.VideoCapture(self.camera_id, cv2.CAP_V4L)
        self.camera_capture.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
        self.camera_capture.set(cv2.CAP_PROP_FRAME_WIDTH, width)
        self.camera_capture.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
        self.camera_capture.set(cv2.CAP_PROP_FPS, fps)

        real_width = self.camera_capture.get(cv2.CAP_PROP_FRAME_WIDTH)
        real_height = self.camera_capture.get(cv2.CAP_PROP_FRAME_HEIGHT)
        real_fps = self.camera_capture.get(cv2.CAP_PROP_FPS)

        logger.info(f"Otwieranie kamery: {self.camera_id} z ustawieniami: [szerokość:{real_width}, wysokość:{real_height}, fps: {real_fps}]")

        threading.Thread(target=self.reading_loop).start()

        counter = 100
        while not self.ready and counter > 0:
            time.sleep(0.1)
            counter -= 1

        if not self.ready:
            raise Exception(f"Błąd kamery {self.camera_id} - brak odczytu przez 10 sekund.")


    def reading_loop(self):
        while not self.closed:
            ret, frame = self.camera_capture.read()

            if not ret:
                if not self.closed:
                    logger.error("Błąd odczytu klatki!")
                break

            self.ready = True
            self.frame = frame


    def close_camera(self):
        self.closed = True
        self.camera_capture.release()
        logger.info("Wyłączono kamerę")


    def get_frame(self):
        return self.frame

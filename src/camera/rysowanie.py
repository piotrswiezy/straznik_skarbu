import cv2

from camera.figure import Rectangle


def rysuj_prostokaty(frame, list_rect: list[Rectangle], rect_color=(0, 255, 0)):
    for rect in list_rect:
        cv2.rectangle(frame, rect.top_left(), rect.bottom_right(), rect_color, 4)
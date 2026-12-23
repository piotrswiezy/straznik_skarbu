import cv2
from camera.figure import Rectangle


def wykryj_twarze(frame) -> list[Rectangle]:
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(60, 60)
    )

    rects = []
    for (x, y, w, h) in faces:
        rects.append(Rectangle(x, y, w, h))

    return rects
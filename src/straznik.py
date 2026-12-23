import logging

import cv2

from camera import detekcja, rysowanie
from camera.camera import Camera


def __main__():
    logging.basicConfig(level=logging.DEBUG)
    WINDOW_NAME = "Camera view"

    camera = Camera("")
    camera.open_camera()
    try:
        while True:
            frame = camera.get_frame()

            twarze = detekcja.wykryj_twarze(frame)
            rysowanie.rysuj_prostokaty(frame, twarze)
            # Wyświetlenie obrazu w oknie
            cv2.imshow(WINDOW_NAME, frame)

            # Czekaj 1 ms na naciśnięcie klawisza 'q', aby przerwać pętlę
            key_pressed = cv2.waitKey(100) & 0xFF
            if key_pressed == 27 or key_pressed == ord('q'):
                break 

            try:
                if cv2.getWindowProperty(WINDOW_NAME, cv2.WND_PROP_VISIBLE) < 1:
                    pass
                    # print(f"window closed - {cv2.getWindowProperty(WINDOW_NAME, cv2.WND_PROP_VISIBLE)}")
                    # break
            except cv2.error:
                print("error")
                break

    finally:
        camera.close_camera()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    __main__()

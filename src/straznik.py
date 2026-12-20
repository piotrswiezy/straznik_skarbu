import cv2
from src.camera.camera import Camera


def __main__():
    camera = Camera("C270")
    camera.open_camera()
    try:
        while True:
            frame = camera.get_frame()
            # Wyświetlenie obrazu w oknie
            cv2.imshow('Podglad z kamery', frame)

            # Czekaj 1 ms na naciśnięcie klawisza 'q', aby przerwać pętlę
            if cv2.waitKey(100) & 0xFF == ord('q'):
                break
    finally:
        camera.close_camera()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    __main__()
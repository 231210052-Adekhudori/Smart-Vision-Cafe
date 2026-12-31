import cv2

CAMERA_INDEX = 0  # 0 = webcam laptop, 1 = webcam USB


def buka_kamera():
    kamera = cv2.VideoCapture(CAMERA_INDEX)
    if not kamera.isOpened():
        raise SystemExit("Webcam tidak bisa dibuka. Coba ganti CAMERA_INDEX.")
    return kamera


if __name__ == "__main__":
    kamera = buka_kamera()
    while True:
        berhasil, frame = kamera.read()
        if not berhasil:
            print("Gambar dari webcam tidak terbaca.")
            break
        cv2.imshow("Tes Webcam - tekan Q untuk keluar", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    kamera.release()
    cv2.destroyAllWindows()

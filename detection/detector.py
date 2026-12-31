import cv2
from ultralytics import YOLO

from camera import buka_kamera

BATAS_YAKIN = 0.5  # turunkan ke 0.35 jika orang sering tidak terdeteksi
model = YOLO("yolo11n.pt")  # terunduh otomatis saat pertama kali dijalankan


def deteksi_orang(frame):
    """Mengembalikan daftar (x1, y1, x2, y2, confidence) untuk setiap orang."""
    hasil = model(frame, classes=[0], conf=BATAS_YAKIN, verbose=False)[0]
    orang = []
    for kotak in hasil.boxes:
        x1, y1, x2, y2 = map(int, kotak.xyxy[0].tolist())
        orang.append((x1, y1, x2, y2, float(kotak.conf[0])))
    return orang


def gambar_orang(frame, orang):
    for x1, y1, x2, y2, yakin in orang:
        cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 128, 0), 2)
        cv2.putText(frame, f"Orang {yakin:.2f}", (x1, max(y1 - 8, 15)),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 128, 0), 2)


if __name__ == "__main__":
    kamera = buka_kamera()
    while True:
        berhasil, frame = kamera.read()
        if not berhasil:
            print("Gambar dari webcam tidak terbaca.")
            break
        gambar_orang(frame, deteksi_orang(frame))
        cv2.imshow("Tes YOLO - tekan Q untuk keluar", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    kamera.release()
    cv2.destroyAllWindows()

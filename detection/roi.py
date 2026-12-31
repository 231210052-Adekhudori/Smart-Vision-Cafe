import json
import time
from pathlib import Path

import cv2

from camera import buka_kamera

JUMLAH_MEJA = 5
JEDA_KOSONG = 5  # detik tanpa orang sebelum meja dianggap kosong
FILE_ROI = Path(__file__).with_name("roi.json")


def baca_roi():
    if not FILE_ROI.exists():
        raise SystemExit("roi.json belum ada. Jalankan: python detection/roi.py")
    return json.loads(FILE_ROI.read_text())


def yakin_di_meja(roi, orang):
    """Confidence tertinggi dari orang yang berada di area meja, atau None."""
    x, y, lebar, tinggi = roi
    nilai = []
    for x1, y1, x2, y2, yakin in orang:
        titik_x, titik_y = (x1 + x2) // 2, y2  # titik tengah bawah
        if x <= titik_x <= x + lebar and y <= titik_y <= y + tinggi:
            nilai.append(yakin)
    return max(nilai) if nilai else None


class StatusMeja:
    def __init__(self, daftar_roi):
        self.daftar_roi = daftar_roi
        self.mulai = time.time()
        self.terakhir_terisi = {}

    def perbarui(self, orang, sekarang=None):
        """orang = daftar deteksi, atau None jika gambar kamera tidak terbaca."""
        sekarang = time.time() if sekarang is None else sekarang
        hasil = {}
        for kode, roi in self.daftar_roi.items():
            if orang is None:
                hasil[kode] = ("tidak diketahui", 0.0)
                continue
            yakin = yakin_di_meja(roi, orang)
            if yakin is not None:
                self.terakhir_terisi[kode] = (sekarang, yakin)
                hasil[kode] = ("terisi", yakin)
            elif kode in self.terakhir_terisi:
                waktu, yakin_lama = self.terakhir_terisi[kode]
                if sekarang - waktu < JEDA_KOSONG:
                    hasil[kode] = ("terisi", yakin_lama)
                else:
                    hasil[kode] = ("kosong", 0.0)
            elif sekarang - self.mulai < JEDA_KOSONG:
                hasil[kode] = ("tidak diketahui", 0.0)
            else:
                hasil[kode] = ("kosong", 0.0)
        return hasil


def buat_roi():
    kamera = buka_kamera()
    while True:
        berhasil, frame = kamera.read()
        if not berhasil:
            raise SystemExit("Gambar dari webcam tidak terbaca.")
        cv2.imshow("Tekan SPASI untuk memotret", frame)
        if cv2.waitKey(1) & 0xFF == ord(" "):
            break
    kamera.release()
    cv2.destroyAllWindows()

    tinggi_gambar = frame.shape[0]
    daftar = {}
    for nomor in range(1, JUMLAH_MEJA + 1):
        kode = f"M{nomor:02d}"
        print(f"Tarik kotak untuk {kode}, lalu tekan ENTER")
        x, y, lebar, tinggi = map(int, cv2.selectROI(f"Area {kode}", frame))
        cv2.destroyAllWindows()
        if lebar == 0 or tinggi == 0:
            print("Tidak ada kotak, proses dihentikan.")
            break
        if y + tinggi >= tinggi_gambar - 10:  # kotak menyentuh tepi bawah
            tinggi = tinggi_gambar - y
        daftar[kode] = [x, y, lebar, tinggi]
        cv2.rectangle(frame, (x, y), (x + lebar, y + tinggi), (0, 255, 0), 2)
        cv2.putText(frame, kode, (x + 5, y + 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    if daftar:
        FILE_ROI.write_text(json.dumps(daftar, indent=2))
        print(f"{len(daftar)} area meja tersimpan di {FILE_ROI.name}")


if __name__ == "__main__":
    buat_roi()

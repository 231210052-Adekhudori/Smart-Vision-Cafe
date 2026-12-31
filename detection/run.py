import time

import cv2
import requests

from camera import buka_kamera
from detector import deteksi_orang, gambar_orang
from roi import StatusMeja, baca_roi

# Isi dengan alamat endpoint dari Ade, contoh:
# ENDPOINT = "http://127.0.0.1:5001/api/deteksi"
ENDPOINT = ""

WARNA = {
    "kosong": (0, 200, 0),
    "terisi": (0, 0, 255),
        "tidak diketahui": (0, 255, 255),
}


def kirim(kode, status, yakin):
    """Mengirim satu status ke backend. True jika berhasil."""
    if not ENDPOINT:
        return True
    data = {"table_code": kode, "status": status, "confidence": round(yakin, 2)}
    try:
        requests.post(ENDPOINT, json=data, timeout=2).raise_for_status()
        return True
    except requests.RequestException as error:
        print("Gagal mengirim ke backend:", error)
        return False


def main():
    daftar_roi = baca_roi()
    status_meja = StatusMeja(daftar_roi)
    kamera = buka_kamera()
    terkirim = {}
    coba_lagi = 0

    while True:
        berhasil, frame = kamera.read()
        orang = deteksi_orang(frame) if berhasil else None
        hasil = status_meja.perbarui(orang)

        for kode, (status, yakin) in hasil.items():
            if terkirim.get(kode) != status and time.time() >= coba_lagi:
                if kirim(kode, status, yakin):
                    terkirim[kode] = status
                    print(f"{time.strftime('%H:%M:%S')} {kode}: {status} ({yakin:.2f})")
                else:
                    coba_lagi = time.time() + 5

        if not berhasil:
            print("Kamera terputus. Program berhenti.")
            break

        gambar_orang(frame, orang)
        for kode, (x, y, lebar, tinggi) in daftar_roi.items():
            status = hasil[kode][0]
            cv2.rectangle(frame, (x, y), (x + lebar, y + tinggi), WARNA[status], 2)
            cv2.putText(frame, f"{kode} {status}", (x + 5, y + 25),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, WARNA[status], 2)
        cv2.imshow("Smart Vision Cafe - tekan Q untuk keluar", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    kamera.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

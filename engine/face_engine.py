"""
Engine pengenalan wajah (deteksi wajah, ekstraksi 128-d embedding, dan pencocokan).
Mendukung dua mode:
  1. Mode Kamera Real-Time (OpenCV + face_recognition)
  2. Mode Simulasi (--sim) untuk pengujian tanpa kamera
"""

import cv2
import face_recognition

from config.settings import config


def rekam_wajah(sim_mode=False):
    """
    Merekam sampel wajah pengguna baru dan mengekstrak vektor embedding 128 dimensi.
    Return: (berhasil: bool, embedding_list atau pesan_error: str)
    """
    if sim_mode:
        # Mode simulasi mengembalikan vektor dummy 128 dimensi
        return True, [0.0] * 128

    cap = None
    try:
        cap = cv2.VideoCapture(config["camera_index"])
        if not cap.isOpened():
            return False, f"Kamera indeks {config['camera_index']} tidak dapat dibuka."

        pesan_status = "Hadapkan wajah | SPASI: Ambil Foto | Q: Batal"
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                return False, "Gagal membaca frame dari kamera."

            # Perkecil frame untuk deteksi bounding box agar preview tetap lancar
            small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
            rgb_small = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
            lokasi_wajah = face_recognition.face_locations(rgb_small)

            # Gambar kotak di sekitar wajah yang terdeteksi
            tampilan = frame.copy()
            for top, right, bottom, left in lokasi_wajah:
                cv2.rectangle(
                    tampilan,
                    (left * 2, top * 2),
                    (right * 2, bottom * 2),
                    (0, 255, 0),
                    2,
                )

            cv2.putText(
                tampilan,
                pesan_status,
                (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.65,
                (0, 255, 255),
                2,
            )
            cv2.imshow("Facial Absenta - Rekam Wajah", tampilan)

            tombol = cv2.waitKey(1) & 0xFF
            if tombol in (ord("q"), ord("Q"), 27):  # Q atau ESC
                return False, "Perekaman wajah dibatalkan."

            if tombol == 32:  # SPASI
                rgb_full = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                lokasi_full = face_recognition.face_locations(rgb_full)

                if len(lokasi_full) == 0:
                    pesan_status = "Wajah tidak terdeteksi! Coba lagi."
                elif len(lokasi_full) > 1:
                    pesan_status = "Terdeteksi >1 wajah! Pastikan hanya 1 orang."
                else:
                    encodings = face_recognition.face_encodings(rgb_full, lokasi_full)
                    if encodings:
                        return True, encodings[0].tolist()
                    pesan_status = "Gagal mengekstrak fitur wajah! Coba lagi."

    except Exception as e:
        return False, f"Terjadi error pada kamera: {e}"
    finally:
        if cap is not None:
            cap.release()
        cv2.destroyAllWindows()
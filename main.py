"""
==========================================================
  Facial Absenta - Prototype CLI Absensi Face Recognition
  Kelompok 7 | Literasi TIK
==========================================================
Catatan Prototype:
  - Tidak menggunakan database (data disimpan di dictionary)
  - Face recognition disimulasikan dengan input teks
  - Login admin menggunakan kredensial statis
  - Parameter filter rekap absensi bersifat statis
"""
from services.user_service import kelola_pengguna
from datetime import datetime
from cli.utils import header, garis, tekan_enter
from cli.menu import login_admin
from services.user_service import data_pengguna
from services.attendance_service import catat_kehadiran, riwayat_absensi
from config.settings import config
from services.report_service import rekap_absensi
from services.configuration_service import konfigurasi_sistem
# ============================================================
# DATA STATIS (pengganti database)
# ============================================================

# Konfigurasi sistem (bisa diubah via menu)

# Counter untuk generate ID pengguna baru
_id_counter = len(data_pengguna) + 1

# ============================================================
# MENU UTAMA
# ============================================================

def menu_utama():
    """Loop utama aplikasi."""
    while True:
        header("FACIAL ABSENTA - Sistem Absensi Face Recognition")
        print("  1. Catat Kehadiran")
        print("  2. Kelola Data Pengguna")
        print("  3. Rekap Absensi dan Pelaporan")
        print("  4. Konfigurasi Sistem")
        print("  0. Keluar")

        pilihan = input("\n  Masukkan pilihan menu: ").strip()

        if pilihan == "1":
            # Menu 1 tidak perlu login admin
            catat_kehadiran()

        elif pilihan in ("2", "3", "4"):
            # Menu 2, 3, 4 memerlukan login admin
            if login_admin():
                if pilihan == "2":
                    kelola_pengguna()
                elif pilihan == "3":
                    rekap_absensi()
                elif pilihan == "4":
                    konfigurasi_sistem()

        elif pilihan == "0":
            header("TERIMA KASIH")
            print("  Aplikasi Facial Absenta ditutup.")
            garis()
            break
        else:
            print("\n  [!] Pilihan tidak valid. Silakan coba lagi.")
            tekan_enter()


# ============================================================
# ENTRY POINT
# ============================================================

if __name__ == "__main__":
    menu_utama()

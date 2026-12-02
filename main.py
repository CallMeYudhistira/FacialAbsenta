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

# ============================================================
# DATA STATIS (pengganti database)
# ============================================================

# Konfigurasi sistem (bisa diubah via menu)
config = {
    "camera_index": 0,
    "threshold": 0.6,
    "anti_duplicate_delay_menit": 30,
}

# Riwayat absensi: list of dict
riwayat_absensi = [
    {"id_pengguna": "USR001", "nama": "Budi Santoso", "waktu": "2026-11-06 08:01:23", "status": "Hadir"},
    {"id_pengguna": "USR002", "nama": "Siti Aminah", "waktu": "2026-11-06 08:05:47", "status": "Hadir"},
]

# Counter untuk generate ID pengguna baru
_id_counter = len(data_pengguna) + 1

# ============================================================
# MENU 1: CATAT KEHADIRAN (Presensi Real-Time)
# ============================================================

def catat_kehadiran():
    """
    Simulasi presensi real-time:
    - Simulasi scan wajah (user mengetik ID pengguna)
    - Cocokkan dengan data terdaftar
    - Cek anti-duplikasi
    - Catat ke riwayat atau tandai Unknown
    """
    header("CATAT KEHADIRAN (Simulasi Face Scan)")

    print("  [Kamera aktif - simulasi scanning wajah...]")
    print(f"  Konfigurasi: Threshold={config['threshold']}, "
          f"Delay={config['anti_duplicate_delay_menit']} menit\n")

    id_terdeteksi = input("  Masukkan ID Pengguna yang terdeteksi\n"
                          "  (ketik 'unknown' jika wajah tidak dikenali): ").strip()

    waktu_sekarang = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # --- Wajah tidak dikenali ---
    if id_terdeteksi.lower() == "unknown":
        print("\n  [!] Wajah tidak dikenali (Unknown).")
        print(f"  [LOG] {waktu_sekarang} - Wajah tidak dikenal terdeteksi.")
        tekan_enter()
        return

    # --- Cek apakah ID terdaftar ---
    if id_terdeteksi not in data_pengguna:
        print(f"\n  [✗] ID '{id_terdeteksi}' tidak ditemukan dalam data.")
        tekan_enter()
        return

    pengguna = data_pengguna[id_terdeteksi]

    # --- Cek duplikasi absensi (simulasi sederhana: cek tanggal hari ini) ---
    hari_ini = datetime.now().strftime("%Y-%m-%d")
    sudah_absen = False
    for record in riwayat_absensi:
        if record["id_pengguna"] == id_terdeteksi and record["waktu"].startswith(hari_ini):
            sudah_absen = True
            break

    if sudah_absen:
        print(f"\n  [!] {pengguna['nama']} sudah melakukan absensi hari ini.")
        print(f"  (Anti-duplikasi aktif: delay {config['anti_duplicate_delay_menit']} menit)")
        tekan_enter()
        return

    # --- Catat kehadiran ---
    record_baru = {
        "id_pengguna": id_terdeteksi,
        "nama": pengguna["nama"],
        "waktu": waktu_sekarang,
        "status": "Hadir",
    }
    riwayat_absensi.append(record_baru)

    print(f"\n  [✓] Kehadiran berhasil dicatat!")
    print(f"      Nama   : {pengguna['nama']}")
    print(f"      NIM/NIP: {pengguna['nim_nip']}")
    print(f"      Waktu  : {waktu_sekarang}")
    tekan_enter()











# ============================================================
# MENU 3: REKAP ABSENSI DAN PELAPORAN
# ============================================================

def rekap_absensi():
    """
    Menampilkan rekap absensi dengan filter statis
    dan opsi ekspor ke CSV/JSON.
    """
    header("REKAP ABSENSI DAN PELAPORAN")

    # --- Parameter filter statis (untuk menyederhanakan prototype) ---
    filter_tanggal = "2026-11-06"
    filter_id = None  # None = tampilkan semua

    print(f"  [Filter statis]")
    print(f"    Tanggal : {filter_tanggal}")
    print(f"    ID      : {'Semua' if filter_id is None else filter_id}")
    garis("-")

    # --- Filter data ---
    hasil = []
    for record in riwayat_absensi:
        cocok_tanggal = record["waktu"].startswith(filter_tanggal)
        cocok_id = (filter_id is None) or (record["id_pengguna"] == filter_id)
        if cocok_tanggal and cocok_id:
            hasil.append(record)

    if not hasil:
        print("  [!] Tidak ada data absensi yang sesuai filter.")
        tekan_enter()
        return

    # --- Tampilkan tabel ---
    print(f"\n  {'No':<5} {'ID':<10} {'Nama':<20} {'Waktu':<22} {'Status'}")
    garis("-")
    for i, r in enumerate(hasil, 1):
        print(f"  {i:<5} {r['id_pengguna']:<10} {r['nama']:<20} "
              f"{r['waktu']:<22} {r['status']}")

    print(f"\n  Total: {len(hasil)} catatan kehadiran")

    # --- Opsi ekspor ---
    garis("-")
    print("\n  Ekspor laporan?")
    print("  1. Ekspor ke CSV")
    print("  2. Ekspor ke JSON")
    print("  0. Tidak, kembali")

    pilihan_ekspor = input("\n  Pilihan: ").strip()

    if pilihan_ekspor == "1":
        nama_file = f"rekap_absensi_{filter_tanggal}.csv"
        print(f"\n  [✓] Laporan berhasil diekspor ke '{nama_file}' (simulasi)")
    elif pilihan_ekspor == "2":
        nama_file = f"rekap_absensi_{filter_tanggal}.json"
        print(f"\n  [✓] Laporan berhasil diekspor ke '{nama_file}' (simulasi)")
    else:
        print("\n  [i] Ekspor dibatalkan.")

    tekan_enter()


# ============================================================
# MENU 4: KONFIGURASI SISTEM
# ============================================================

def konfigurasi_sistem():
    """Mengubah parameter konfigurasi sistem."""
    while True:
        header("KONFIGURASI SISTEM")

        print(f"  Konfigurasi saat ini:")
        print(f"    1. Indeks Kamera           : {config['camera_index']}")
        print(f"    2. Threshold Sensitivitas  : {config['threshold']}")
        print(f"    3. Anti-Duplikasi (menit)  : {config['anti_duplicate_delay_menit']}")
        print(f"    0. Kembali ke Menu Utama")

        pilihan = input("\n  Pilih parameter yang ingin diubah: ").strip()

        if pilihan == "1":
            try:
                nilai = int(input("    Indeks kamera baru: "))
                config["camera_index"] = nilai
                print(f"    [✓] Indeks kamera diubah menjadi {nilai}")
            except ValueError:
                print("    [✗] Input harus berupa angka!")

        elif pilihan == "2":
            try:
                nilai = float(input("    Threshold baru (0.0 - 1.0): "))
                if 0.0 <= nilai <= 1.0:
                    config["threshold"] = nilai
                    print(f"    [✓] Threshold diubah menjadi {nilai}")
                else:
                    print("    [✗] Nilai harus antara 0.0 dan 1.0!")
            except ValueError:
                print("    [✗] Input harus berupa angka desimal!")

        elif pilihan == "3":
            try:
                nilai = int(input("    Delay anti-duplikasi (menit): "))
                config["anti_duplicate_delay_menit"] = nilai
                print(f"    [✓] Delay diubah menjadi {nilai} menit")
            except ValueError:
                print("    [✗] Input harus berupa angka!")

        elif pilihan == "0":
            break
        else:
            print("    [!] Pilihan tidak valid.")

        tekan_enter()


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

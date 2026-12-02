from cli.utils import header, tekan_enter, garis
from config.settings import config
from services.user_service import data_pengguna
from datetime import datetime

# ============================================================
# MENU 1: CATAT KEHADIRAN (Presensi Real-Time)
# ============================================================

# Riwayat absensi: list of dict
riwayat_absensi = [
    {"id_pengguna": "USR001", "nama": "Budi Santoso", "waktu": "2026-11-06 08:01:23", "status": "Hadir"},
    {"id_pengguna": "USR002", "nama": "Siti Aminah", "waktu": "2026-11-06 08:05:47", "status": "Hadir"},
]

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
"""
Menu utama & sub-menu CLI (semua interaksi terminal ada di sini).
Layer ini hanya menangani tampilan dan input, lalu memanggil layer services.
"""

from cli.utils import gagal, garis, header, info, peringatan, sukses, tekan_enter
from config.settings import config, simpan_config
from services.attendance_service import proses_kehadiran
from services.auth_service import validasi_login
from services.report_service import (
    ekspor_csv,
    ekspor_excel,
    ekspor_json,
    filter_absensi,
    validasi_tanggal,
)
from services.user_service import (
    daftar_pengguna_baru,
    edit_data_pengguna,
    hapus_data_pengguna,
    lihat_pengguna,
    lihat_semua_pengguna,
)


# ============================================================
# LOGIN ADMIN (UI)
# ============================================================

def menu_login_admin():
    """Menampilkan form login dan memvalidasi kredensial administrator."""
    header("LOGIN ADMINISTRATOR")
    username = input("  Username : ")
    password = input("  Password : ")

    if validasi_login(username, password):
        sukses("\n  [✓] Login berhasil! Selamat datang, Admin.")
        return True

    gagal("\n  [✗] Username atau password salah!")
    tekan_enter()
    return False

# ============================================================
# MENU 1: CATAT KEHADIRAN
# ============================================================

def menu_catat_kehadiran(sim_mode=False):
    """UI untuk proses pencatatan kehadiran real-time / simulasi."""
    label_mode = "Simulasi" if sim_mode else "Kamera Real-Time"
    header(f"CATAT KEHADIRAN ({label_mode})")

    info(
        f"  Konfigurasi aktif: Kamera={config['camera_index']}, "
        f"Threshold={config['threshold']}, Delay={config['anti_duplicate_delay_menit']} menit\n"
    )

    status, detail = proses_kehadiran(sim_mode=sim_mode)

    if status == "batal":
        peringatan(f"\n  [i] {detail}")

    elif status == "error_kamera":
        gagal(f"\n  [✗] {detail}")
        peringatan("  [i] Tips: Periksa koneksi kamera atau jalankan dengan flag '--sim'.")

    elif status == "unknown":
        peringatan("\n  [!] Wajah tidak dikenali (Unknown).")
        peringatan(f"  [LOG] {detail}")

    elif status == "tidak_ditemukan":
        gagal(f"\n  [✗] ID '{detail}' tidak ditemukan dalam data.")

    elif status == "duplikat":
        peringatan(
            f"\n  [!] {detail['nama']} baru saja melakukan absensi "
            f"(anti-duplikasi: jeda {detail['delay']} menit, coba lagi ~{detail['sisa_menit']} menit lagi)."
        )

    elif status == "berhasil":
        sukses("\n  [✓] Kehadiran berhasil dicatat!")
        print(f"      ID      : {detail['id_pengguna']}")
        print(f"      Nama    : {detail['nama']}")
        print(f"      NIM/NIP : {detail['nim_nip']}")
        print(f"      Role    : {detail['role']}")
        print(f"      Waktu   : {detail['waktu']}")

    tekan_enter()

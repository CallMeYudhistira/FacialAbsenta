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
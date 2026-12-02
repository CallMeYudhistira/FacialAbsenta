"""
Menu utama & sub-menu CLI (semua input/print ada di sini).
Layer ini hanya menangani tampilan dan input, lalu memanggil services.
"""

from cli.utils import header
from config.settings import ADMIN_USERNAME, ADMIN_PASSWORD
from services.auth_service import validasi_login

# ============================================================
# FUNGSI: LOGIN ADMINISTRATOR
# ============================================================
def login_admin():
    """Autentikasi administrator dengan kredensial statis."""
    header("LOGIN ADMINISTRATOR")
    username = input("  Username : ")
    password = input("  Password : ")

    if validasi_login(username, password):
        print("\n  [✓] Login berhasil! Selamat datang, Admin.")
        return True
    else:
        print("\n  [✗] Username atau password salah!")
        return False

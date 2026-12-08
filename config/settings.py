"""
Konfigurasi sistem & kredensial untuk Facial Absenta.
Membaca dan menyimpan nilai konfigurasi ke file .env (menggunakan python-dotenv).
"""

import os
from pathlib import Path
from dotenv import load_dotenv, set_key

# Path root project & file .env
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

# Muat variabel dari .env jika file tersedia
load_dotenv(dotenv_path=ENV_PATH)

# Kredensial admin default (digunakan untuk inisialisasi akun admin di DB)
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

def _baca_int(nama_env, default):
    """Membaca integer dari environment variable dengan fallback aman."""
    try:
        return int(os.getenv(nama_env, default))
    except (TypeError, ValueError):
        return default


def _baca_float(nama_env, default):
    """Membaca float dari environment variable dengan fallback aman."""
    try:
        return float(os.getenv(nama_env, default))
    except (TypeError, ValueError):
        return default


# Konfigurasi teknis sistem (dapat diubah saat runtime via Menu 4)
config = {
    "camera_index": _baca_int("CAMERA_INDEX", 0),
    "threshold": _baca_float("TOLERANCE_THRESHOLD", 0.6),
    "anti_duplicate_delay_menit": _baca_int("ANTI_DUPLICATE_DELAY", 30),
}
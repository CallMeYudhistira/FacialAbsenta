"""
Konfigurasi sistem & kredensial untuk Facial Absenta.
Membaca dan menyimpan nilai konfigurasi ke file .env (menggunakan python-dotenv).
"""

import os
from pathlib import Path
from dotenv import load_dotenv

# Path root project & file .env
BASE_DIR = Path(__file__).resolve().parent.parent
ENV_PATH = BASE_DIR / ".env"

# Muat variabel dari .env jika file tersedia
load_dotenv(dotenv_path=ENV_PATH)

# Kredensial admin default (digunakan untuk inisialisasi akun admin di DB)
ADMIN_USERNAME = os.getenv("ADMIN_USERNAME", "admin")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD", "admin123")

def _resolve_path(raw_path):
    """Mengubah path relatif menjadi path absolut terhadap root project."""
    p = Path(raw_path)
    return str(p if p.is_absolute() else BASE_DIR / p)


# Path penyimpanan folder CSV database, log unknown, dan hasil ekspor laporan
DATA_DIR = _resolve_path(os.getenv("DATA_DIR", "storage/data"))
UNKNOWN_LOG_PATH = _resolve_path(os.getenv("UNKNOWN_LOG_PATH", "logs/unknown_attempts.log"))
EXPORT_DIR = _resolve_path(os.getenv("EXPORT_DIR", "exports"))
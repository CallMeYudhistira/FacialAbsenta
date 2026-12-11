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
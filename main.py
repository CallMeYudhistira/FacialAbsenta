"""
==========================================================
  Facial Absenta - Sistem Absensi Face Recognition
  Kelompok 7 | UPI Kampus Cibiru
==========================================================
Entry point aplikasi.
Jalankan mode normal (kamera):   python main.py
Jalankan mode simulasi (tanpa kamera): python main.py --sim
"""

import argparse

from cli.menu import menu_utama
from storage.db_handler import init_db

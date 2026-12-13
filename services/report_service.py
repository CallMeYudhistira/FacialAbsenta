"""
Logika filter rekap absensi & ekspor laporan nyata ke format CSV, Excel (.xlsx), dan JSON.
"""

from datetime import datetime

KOLOM_LAPORAN = [
    "id_absensi",
    "id_pengguna",
    "nim_nip",
    "nama",
    "role",
    "tanggal_hadir",
    "waktu_hadir",
    "timestamp_hadir",
    "status",
]

def validasi_tanggal(tanggal_str):
    """Memeriksa apakah format tanggal sesuai YYYY-MM-DD."""
    try:
        datetime.strptime(tanggal_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False
"""
Logika filter rekap absensi & ekspor laporan nyata ke format CSV, Excel (.xlsx), dan JSON.
"""

from datetime import datetime
from storage.db_handler import get_riwayat_absensi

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

def filter_absensi(tanggal_mulai=None, tanggal_akhir=None, id_atau_nim=None):
    """
    Mengambil data riwayat absensi dari database berdasarkan filter opsional.
    Return: list of dict catatan kehadiran.
    """
    return get_riwayat_absensi(
        tanggal_mulai=tanggal_mulai or None,
        tanggal_akhir=tanggal_akhir or None,
        id_atau_nim=id_atau_nim or None,
    )
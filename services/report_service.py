"""
Logika filter rekap absensi & ekspor laporan nyata ke format CSV, Excel (.xlsx), dan JSON.
"""

import json
from datetime import datetime
from pathlib import Path

import pandas as pd

from config import settings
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

def _siapkan_path_ekspor(ekstensi, label="rekap"):
    """Membuat folder exports jika belum ada dan mengembalikan path file tujuan."""
    export_dir = Path(settings.EXPORT_DIR)
    export_dir.mkdir(parents=True, exist_ok=True)
    stem_waktu = datetime.now().strftime("%Y%m%d_%H%M%S")
    label_bersih = "".join(c if c.isalnum() or c in "-_" else "_" for c in label)
    return export_dir / f"rekap_absensi_{label_bersih}_{stem_waktu}.{ekstensi}"

def ekspor_csv(data, label="rekap"):
    """Menulis data rekap absensi ke file CSV (.csv) dengan pandas. Return: path file hasil ekspor."""
    path_file = _siapkan_path_ekspor("csv", label)
    df = pd.DataFrame(data).reindex(columns=KOLOM_LAPORAN)
    df.to_csv(path_file, index=False, encoding="utf-8-sig")
    return str(path_file)


def ekspor_json(data, label="rekap"):
    """Menulis data rekap absensi ke file JSON (.json). Return: path file hasil ekspor."""
    path_file = _siapkan_path_ekspor("json", label)
    with open(path_file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    return str(path_file)
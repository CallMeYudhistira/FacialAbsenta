"""
Logika filter rekap absensi & ekspor laporan nyata ke format CSV, Excel (.xlsx), dan JSON.
"""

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
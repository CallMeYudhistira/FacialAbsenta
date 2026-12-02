from cli.utils import header, tekan_enter, garis
from config.settings import config
from services.user_service import data_pengguna
from attendance_service import riwayat_absensi


# ============================================================
# MENU 3: REKAP ABSENSI DAN PELAPORAN
# ============================================================

def rekap_absensi():
    """
    Menampilkan rekap absensi dengan filter statis
    dan opsi ekspor ke CSV/JSON.
    """
    header("REKAP ABSENSI DAN PELAPORAN")

    # --- Parameter filter statis (untuk menyederhanakan prototype) ---
    filter_tanggal = "2026-11-06"
    filter_id = None  # None = tampilkan semua

    print(f"  [Filter statis]")
    print(f"    Tanggal : {filter_tanggal}")
    print(f"    ID      : {'Semua' if filter_id is None else filter_id}")
    garis("-")

    # --- Filter data ---
    hasil = []
    for record in riwayat_absensi:
        cocok_tanggal = record["waktu"].startswith(filter_tanggal)
        cocok_id = (filter_id is None) or (record["id_pengguna"] == filter_id)
        if cocok_tanggal and cocok_id:
            hasil.append(record)

    if not hasil:
        print("  [!] Tidak ada data absensi yang sesuai filter.")
        tekan_enter()
        return

    # --- Tampilkan tabel ---
    print(f"\n  {'No':<5} {'ID':<10} {'Nama':<20} {'Waktu':<22} {'Status'}")
    garis("-")
    for i, r in enumerate(hasil, 1):
        print(f"  {i:<5} {r['id_pengguna']:<10} {r['nama']:<20} "
              f"{r['waktu']:<22} {r['status']}")

    print(f"\n  Total: {len(hasil)} catatan kehadiran")

    # --- Opsi ekspor ---
    garis("-")
    print("\n  Ekspor laporan?")
    print("  1. Ekspor ke CSV")
    print("  2. Ekspor ke JSON")
    print("  0. Tidak, kembali")

    pilihan_ekspor = input("\n  Pilihan: ").strip()

    if pilihan_ekspor == "1":
        nama_file = f"rekap_absensi_{filter_tanggal}.csv"
        print(f"\n  [✓] Laporan berhasil diekspor ke '{nama_file}' (simulasi)")
    elif pilihan_ekspor == "2":
        nama_file = f"rekap_absensi_{filter_tanggal}.json"
        print(f"\n  [✓] Laporan berhasil diekspor ke '{nama_file}' (simulasi)")
    else:
        print("\n  [i] Ekspor dibatalkan.")

    tekan_enter()
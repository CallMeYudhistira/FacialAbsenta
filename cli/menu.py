"""
Menu utama & sub-menu CLI (semua interaksi terminal ada di sini).
Layer ini hanya menangani tampilan dan input, lalu memanggil layer services.
"""

from cli.utils import gagal, garis, header, info, peringatan, sukses, tekan_enter
from config.settings import config, simpan_config
from services.attendance_service import proses_kehadiran
from services.auth_service import validasi_login
from services.report_service import (
    ekspor_csv,
    ekspor_excel,
    ekspor_json,
    filter_absensi,
    validasi_tanggal,
)
from services.user_service import (
    daftar_pengguna_baru,
    edit_data_pengguna,
    hapus_data_pengguna,
    lihat_pengguna,
    lihat_semua_pengguna,
)


# ============================================================
# LOGIN ADMIN (UI)
# ============================================================

def menu_login_admin():
    """Menampilkan form login dan memvalidasi kredensial administrator."""
    header("LOGIN ADMINISTRATOR")
    username = input("  Username : ")
    password = input("  Password : ")

    if validasi_login(username, password):
        sukses("\n  [✓] Login berhasil! Selamat datang, Admin.")
        return True

    gagal("\n  [✗] Username atau password salah!")
    tekan_enter()
    return False

# ============================================================
# MENU 1: CATAT KEHADIRAN
# ============================================================

def menu_catat_kehadiran(sim_mode=False):
    """UI untuk proses pencatatan kehadiran real-time / simulasi."""
    label_mode = "Simulasi" if sim_mode else "Kamera Real-Time"
    header(f"CATAT KEHADIRAN ({label_mode})")

    info(
        f"  Konfigurasi aktif: Kamera={config['camera_index']}, "
        f"Threshold={config['threshold']}, Delay={config['anti_duplicate_delay_menit']} menit\n"
    )

    status, detail = proses_kehadiran(sim_mode=sim_mode)

    if status == "batal":
        peringatan(f"\n  [i] {detail}")

    elif status == "error_kamera":
        gagal(f"\n  [✗] {detail}")
        peringatan("  [i] Tips: Periksa koneksi kamera atau jalankan dengan flag '--sim'.")

    elif status == "unknown":
        peringatan("\n  [!] Wajah tidak dikenali (Unknown).")
        peringatan(f"  [LOG] {detail}")

    elif status == "tidak_ditemukan":
        gagal(f"\n  [✗] ID '{detail}' tidak ditemukan dalam data.")

    elif status == "duplikat":
        peringatan(
            f"\n  [!] {detail['nama']} baru saja melakukan absensi "
            f"(anti-duplikasi: jeda {detail['delay']} menit, coba lagi ~{detail['sisa_menit']} menit lagi)."
        )

    elif status == "berhasil":
        sukses("\n  [✓] Kehadiran berhasil dicatat!")
        print(f"      ID      : {detail['id_pengguna']}")
        print(f"      Nama    : {detail['nama']}")
        print(f"      NIM/NIP : {detail['nim_nip']}")
        print(f"      Role    : {detail['role']}")
        print(f"      Waktu   : {detail['waktu']}")

    tekan_enter()

# ============================================================
# MENU 2: KELOLA DATA PENGGUNA
# ============================================================

def menu_kelola_pengguna(sim_mode=False):
    """Sub-menu manajemen data pengguna."""
    while True:
        header("KELOLA DATA PENGGUNA")
        print("  1. Pendaftaran Pengguna Baru")
        print("  2. Tampilkan Data Pengguna")
        print("  3. Edit Data Pengguna")
        print("  4. Hapus Data Pengguna")
        print("  0. Kembali ke Menu Utama")

        pilihan = input("\n  Masukkan pilihan: ").strip()

        if pilihan == "1":
            _ui_daftar_pengguna(sim_mode=sim_mode)
        elif pilihan == "2":
            _ui_tampilkan_pengguna()
        elif pilihan == "3":
            _ui_edit_pengguna()
        elif pilihan == "4":
            _ui_hapus_pengguna()
        elif pilihan == "0":
            break
        else:
            peringatan("  [!] Pilihan tidak valid.")
            tekan_enter()


def _ui_daftar_pengguna(sim_mode=False):
    """UI untuk registrasi pengguna baru + perekaman biometrik wajah."""
    header("PENDAFTARAN PENGGUNA BARU")

    nim_nip = input("  NIM/NIP                     : ").strip()
    nama = input("  Nama Lengkap                : ").strip()
    role = input("  Role (Mahasiswa/Dosen/Staf) : ").strip()

    if not sim_mode and nim_nip and nama and role:
        info("\n  Membuka kamera untuk merekam wajah...")

    berhasil, hasil = daftar_pengguna_baru(nim_nip, nama, role, sim_mode=sim_mode)

    if not berhasil:
        gagal(f"\n  [✗] {hasil}")
    else:
        pengguna = lihat_pengguna(hasil)
        sukses("\n  [✓] Pengguna berhasil didaftarkan!")
        print(f"      ID      : {hasil}")
        print(f"      Nama    : {pengguna['nama']}")
        print(f"      NIM/NIP : {pengguna['nim_nip']}")
        print(f"      Role    : {pengguna['role']}")
        print("      Wajah   : Vektor biometrik tersimpan")

    tekan_enter()


def _ui_tampilkan_pengguna():
    """UI untuk menampilkan seluruh data pengguna terdaftar."""
    header("DATA PENGGUNA TERDAFTAR")

    semua = lihat_semua_pengguna()
    if not semua:
        peringatan("  [!] Belum ada data pengguna.")
        tekan_enter()
        return

    print(f"  {'ID':<8} {'NIM/NIP':<14} {'Nama':<20} {'Role':<12} {'Wajah'}")
    garis("-", 64)
    for uid, data in semua.items():
        status_wajah = "✓" if data["wajah_terdaftar"] else "✗"
        print(
            f"  {uid:<8} {data['nim_nip']:<14} {data['nama']:<20} "
            f"{data['role']:<12} {status_wajah}"
        )

    tekan_enter()


def _ui_edit_pengguna():
    """UI untuk mengedit data pengguna."""
    header("EDIT DATA PENGGUNA")

    uid = input("  Masukkan ID Pengguna: ").strip()
    pengguna = lihat_pengguna(uid)

    if pengguna is None:
        gagal(f"\n  [✗] ID '{uid}' tidak ditemukan.")
        tekan_enter()
        return

    print("\n  Data saat ini:")
    print(f"    Nama    : {pengguna['nama']}")
    print(f"    NIM/NIP : {pengguna['nim_nip']}")
    print(f"    Role    : {pengguna['role']}")

    print("\n  Masukkan data baru (kosongkan jika tidak ingin mengubah):")
    nama_baru = input(f"    Nama    [{pengguna['nama']}]: ").strip()
    nim_baru = input(f"    NIM/NIP [{pengguna['nim_nip']}]: ").strip()
    role_baru = input(f"    Role    [{pengguna['role']}]: ").strip()

    berhasil, pesan = edit_data_pengguna(uid, nama=nama_baru, nim_nip=nim_baru, role=role_baru)
    if berhasil:
        sukses(f"\n  [✓] {pesan}")
    else:
        gagal(f"\n  [✗] {pesan}")
    tekan_enter()


def _ui_hapus_pengguna():
    """UI untuk menghapus data pengguna."""
    header("HAPUS DATA PENGGUNA")

    uid = input("  Masukkan ID Pengguna: ").strip()
    pengguna = lihat_pengguna(uid)

    if pengguna is None:
        gagal(f"\n  [✗] ID '{uid}' tidak ditemukan.")
        tekan_enter()
        return

    print("\n  Data yang akan dihapus:")
    print(f"    Nama    : {pengguna['nama']}")
    print(f"    NIM/NIP : {pengguna['nim_nip']}")
    print(f"    Role    : {pengguna['role']}")

    konfirmasi = input("\n  Yakin ingin menghapus? (y/n): ").strip().lower()

    if konfirmasi == "y":
        hapus_data_pengguna(uid)
        sukses(f"\n  [✓] Pengguna '{uid}' dan data biometriknya berhasil dihapus.")
    else:
        info("\n  [i] Penghapusan dibatalkan.")

    tekan_enter()

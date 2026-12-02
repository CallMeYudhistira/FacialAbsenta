from cli.utils import header, tekan_enter, garis


# Data pengguna terdaftar: { id: { nama, nim_nip, jabatan, wajah_terdaftar } }
data_pengguna = {
    "USR001": {
        "nama": "Budi Santoso",
        "nim_nip": "2201001",
        "jabatan": "Mahasiswa",
        "wajah_terdaftar": True,  # simulasi: wajah sudah direkam
    },
    "USR002": {
        "nama": "Siti Aminah",
        "nim_nip": "2201002",
        "jabatan": "Mahasiswa",
        "wajah_terdaftar": True,
    },
}

# ============================================================
# MENU 2: KELOLA DATA PENGGUNA
# ============================================================

def kelola_pengguna():
    """Sub-menu manajemen data pengguna."""
    global _id_counter

    while True:
        header("KELOLA DATA PENGGUNA")
        print("  1. Pendaftaran Pengguna Baru")
        print("  2. Tampilkan Data Pengguna")
        print("  3. Edit Data Pengguna")
        print("  4. Hapus Data Pengguna")
        print("  0. Kembali ke Menu Utama")

        pilihan = input("\n  Masukkan pilihan: ").strip()

        if pilihan == "1":
            daftar_pengguna_baru()
        elif pilihan == "2":
            tampilkan_pengguna()
        elif pilihan == "3":
            edit_pengguna()
        elif pilihan == "4":
            hapus_pengguna()
        elif pilihan == "0":
            break
        else:
            print("  [!] Pilihan tidak valid.")
            tekan_enter()

def daftar_pengguna_baru():
    """Registrasi pengguna baru + simulasi rekam wajah."""
    global _id_counter

    header("PENDAFTARAN PENGGUNA BARU")

    nim_nip = input("  NIM/NIP       : ").strip()
    nama    = input("  Nama Lengkap  : ").strip()
    jabatan = input("  Jabatan       : ").strip()

    if not nim_nip or not nama or not jabatan:
        print("\n  [✗] Semua field harus diisi!")
        tekan_enter()
        return

    # Simulasi rekam wajah
    print("\n  [Kamera aktif - memotret wajah pengguna...]")
    print("  [Mengekstrak vektor biometrik wajah...]")

    id_baru = f"USR{_id_counter:03d}"
    _id_counter += 1

    data_pengguna[id_baru] = {
        "nama": nama,
        "nim_nip": nim_nip,
        "jabatan": jabatan,
        "wajah_terdaftar": True,
    }

    print(f"\n  [✓] Pengguna berhasil didaftarkan!")
    print(f"      ID      : {id_baru}")
    print(f"      Nama    : {nama}")
    print(f"      NIM/NIP : {nim_nip}")
    print(f"      Jabatan : {jabatan}")
    print(f"      Wajah   : Terekam")
    tekan_enter()

def tampilkan_pengguna():
    """Menampilkan seluruh data pengguna terdaftar."""
    header("DATA PENGGUNA TERDAFTAR")

    if not data_pengguna:
        print("  [!] Belum ada data pengguna.")
        tekan_enter()
        return

    print(f"  {'ID':<10} {'Nama':<20} {'NIM/NIP':<12} {'Jabatan':<15} {'Wajah'}")
    garis("-")
    for uid, data in data_pengguna.items():
        status_wajah = "✓" if data["wajah_terdaftar"] else "✗"
        print(f"  {uid:<10} {data['nama']:<20} {data['nim_nip']:<12} "
              f"{data['jabatan']:<15} {status_wajah}")
    tekan_enter()


def edit_pengguna():
    """Edit data pengguna berdasarkan ID."""
    header("EDIT DATA PENGGUNA")

    uid = input("  Masukkan ID Pengguna: ").strip()

    if uid not in data_pengguna:
        print(f"\n  [✗] ID '{uid}' tidak ditemukan.")
        tekan_enter()
        return

    pengguna = data_pengguna[uid]
    print(f"\n  Data saat ini:")
    print(f"    Nama    : {pengguna['nama']}")
    print(f"    NIM/NIP : {pengguna['nim_nip']}")
    print(f"    Jabatan : {pengguna['jabatan']}")

    print(f"\n  Masukkan data baru (kosongkan jika tidak ingin mengubah):")
    nama_baru    = input(f"    Nama    [{pengguna['nama']}]: ").strip()
    nim_baru     = input(f"    NIM/NIP [{pengguna['nim_nip']}]: ").strip()
    jabatan_baru = input(f"    Jabatan [{pengguna['jabatan']}]: ").strip()

    if nama_baru:
        pengguna["nama"] = nama_baru
    if nim_baru:
        pengguna["nim_nip"] = nim_baru
    if jabatan_baru:
        pengguna["jabatan"] = jabatan_baru

    print(f"\n  [✓] Data pengguna '{uid}' berhasil diperbarui.")
    tekan_enter()


def hapus_pengguna():
    """Hapus data pengguna beserta biometriknya."""
    header("HAPUS DATA PENGGUNA")

    uid = input("  Masukkan ID Pengguna: ").strip()

    if uid not in data_pengguna:
        print(f"\n  [✗] ID '{uid}' tidak ditemukan.")
        tekan_enter()
        return

    pengguna = data_pengguna[uid]
    print(f"\n  Data yang akan dihapus:")
    print(f"    Nama    : {pengguna['nama']}")
    print(f"    NIM/NIP : {pengguna['nim_nip']}")

    konfirmasi = input("\n  Yakin ingin menghapus? (y/n): ").strip().lower()

    if konfirmasi == "y":
        del data_pengguna[uid]
        print(f"\n  [✓] Pengguna '{uid}' dan data biometriknya berhasil dihapus.")
    else:
        print("\n  [i] Penghapusan dibatalkan.")
    tekan_enter()
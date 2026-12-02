from cli.utils import header, tekan_enter, garis
from config.settings import config

# ============================================================
# MENU 4: KONFIGURASI SISTEM
# ============================================================

def konfigurasi_sistem():
    """Mengubah parameter konfigurasi sistem."""
    while True:
        header("KONFIGURASI SISTEM")

        print(f"  Konfigurasi saat ini:")
        print(f"    1. Indeks Kamera           : {config['camera_index']}")
        print(f"    2. Threshold Sensitivitas  : {config['threshold']}")
        print(f"    3. Anti-Duplikasi (menit)  : {config['anti_duplicate_delay_menit']}")
        print(f"    0. Kembali ke Menu Utama")

        pilihan = input("\n  Pilih parameter yang ingin diubah: ").strip()

        if pilihan == "1":
            try:
                nilai = int(input("    Indeks kamera baru: "))
                config["camera_index"] = nilai
                print(f"    [✓] Indeks kamera diubah menjadi {nilai}")
            except ValueError:
                print("    [✗] Input harus berupa angka!")

        elif pilihan == "2":
            try:
                nilai = float(input("    Threshold baru (0.0 - 1.0): "))
                if 0.0 <= nilai <= 1.0:
                    config["threshold"] = nilai
                    print(f"    [✓] Threshold diubah menjadi {nilai}")
                else:
                    print("    [✗] Nilai harus antara 0.0 dan 1.0!")
            except ValueError:
                print("    [✗] Input harus berupa angka desimal!")

        elif pilihan == "3":
            try:
                nilai = int(input("    Delay anti-duplikasi (menit): "))
                config["anti_duplicate_delay_menit"] = nilai
                print(f"    [✓] Delay diubah menjadi {nilai} menit")
            except ValueError:
                print("    [✗] Input harus berupa angka!")

        elif pilihan == "0":
            break
        else:
            print("    [!] Pilihan tidak valid.")

        tekan_enter()
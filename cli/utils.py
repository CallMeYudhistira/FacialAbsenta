# ============================================================
# FUNGSI-FUNGSI UTILITAS
# ============================================================

def garis(char="=", panjang=50):
    print(char * panjang)

def header(judul):
    garis()
    print(f"  {judul}")
    garis()

def tekan_enter():
    input("\n[Tekan Enter untuk kembali ke menu...]")
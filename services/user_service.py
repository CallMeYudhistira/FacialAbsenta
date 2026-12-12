"""
Logika CRUD pengguna (Create, Read, Update, Delete).
"""

from engine.face_engine import rekam_wajah
from storage.db_handler import (
    get_pengguna,
    get_pengguna_by_nim,
    get_semua_pengguna,
    hapus_pengguna,
    tambah_pengguna,
    update_pengguna,
)


def daftar_pengguna_baru(nim_nip, nama, role, sim_mode=False):
    """
    Mendaftarkan pengguna baru + merekam wajah.
    Return: (berhasil: bool, id_baru_atau_pesan_error: str)
    """
    if not nim_nip or not nama or not role:
        return False, "Semua field harus diisi!"

    if get_pengguna_by_nim(nim_nip) is not None:
        return False, f"NIM/NIP '{nim_nip}' sudah terdaftar!"

    ok, hasil_rekam = rekam_wajah(sim_mode=sim_mode)
    if not ok:
        return False, hasil_rekam

    id_baru = tambah_pengguna(nama, nim_nip, role, hasil_rekam)
    return True, id_baru

def lihat_semua_pengguna():
    """Return dictionary seluruh pengguna non-admin."""
    return get_semua_pengguna()

def lihat_pengguna(uid):
    """Return data satu pengguna atau None."""
    pengguna = get_pengguna(uid)
    if pengguna and pengguna["role"] == "Administrator":
        return None
    return pengguna

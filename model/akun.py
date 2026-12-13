"""Class AkunKaryawan: akun login karyawan. Password disimpan dalam bentuk hash, bukan teks asli."""
import hashlib
import secrets

from pengaturan import PANJANG_MINIMAL_PASSWORD


def hitung_hash(salt, password):
    """Mengubah password menjadi kode acak satu arah (tidak bisa dikembalikan ke password asli)."""
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100000).hex()


class AkunKaryawan:
    def __init__(self, id_karyawan, salt, hash_password):
        for nilai in (id_karyawan, salt, hash_password):
            if not isinstance(nilai, str) or nilai == "":
                raise ValueError("Data akun tidak lengkap.")
        # ENCAPSULATION: salt dan hash private; dari luar hanya bisa dicocokkan, tidak bisa dibaca
        self.__id_karyawan = id_karyawan
        self.__salt = salt
        self.__hash_password = hash_password

    @property
    def id_karyawan(self): return self.__id_karyawan

    def password_cocok(self, password):
        return hitung_hash(self.__salt, password) == self.__hash_password

    def ke_dict(self):
        return {"id_karyawan": self.__id_karyawan, "salt": self.__salt, "hash_password": self.__hash_password}


def buat_akun_baru(id_karyawan, password):
    if len(password) < PANJANG_MINIMAL_PASSWORD:
        raise ValueError(f"Password minimal {PANJANG_MINIMAL_PASSWORD} karakter.")
    salt = secrets.token_hex(8)           # salt acak: dua password yang sama tetap punya hash berbeda
    return AkunKaryawan(id_karyawan, salt, hitung_hash(salt, password))


def akun_dari_dict(data):
    return AkunKaryawan(data["id_karyawan"], data["salt"], data["hash_password"])

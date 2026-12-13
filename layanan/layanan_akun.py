"""Class LayananAkun: aturan login (admin dan karyawan) dan password karyawan."""
from model.akun import akun_dari_dict, buat_akun_baru
from pengaturan import NAMA_FILE_AKUN, PASSWORD_ADMIN, USERNAME_ADMIN


class LayananAkun:
    def __init__(self, penyimpanan):
        self.penyimpanan = penyimpanan
        self.daftar_akun = penyimpanan.muat(NAMA_FILE_AKUN, akun_dari_dict)

    def simpan(self):
        self.penyimpanan.simpan(NAMA_FILE_AKUN, self.daftar_akun)

    def cari_akun(self, id_karyawan):
        """Mengembalikan akun karyawan, atau None jika belum membuat password."""
        for akun in self.daftar_akun:
            if akun.id_karyawan == id_karyawan:
                return akun
        return None

    def sudah_punya_akun(self, id_karyawan):
        return self.cari_akun(id_karyawan) is not None

    def password_benar(self, username, password):
        """Username 'admin' dicek ke akun admin; selain itu username adalah ID Karyawan."""
        if username == USERNAME_ADMIN:
            return password == PASSWORD_ADMIN
        akun = self.cari_akun(username)
        return akun is not None and akun.password_cocok(password)

    def buat_akun(self, id_karyawan, password):
        if self.sudah_punya_akun(id_karyawan):
            raise ValueError("Karyawan ini sudah memiliki password.")
        self.daftar_akun.append(buat_akun_baru(id_karyawan, password))
        self.simpan()

    def hapus_akun(self, id_karyawan):
        """Dipakai saat karyawan dihapus atau passwordnya direset admin."""
        akun = self.cari_akun(id_karyawan)
        if akun is not None:
            self.daftar_akun.remove(akun)
            self.simpan()

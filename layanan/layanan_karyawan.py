"""Class LayananKaryawan: aturan pengelolaan data karyawan."""
from alat_umum import kunci_id_karyawan
from model.karyawan import buat_karyawan, karyawan_dari_dict
from pengaturan import NAMA_FILE_KARYAWAN, USERNAME_ADMIN


class LayananKaryawan:
    def __init__(self, penyimpanan):
        self.penyimpanan = penyimpanan
        self.daftar_karyawan = penyimpanan.muat(NAMA_FILE_KARYAWAN, karyawan_dari_dict)

    def simpan(self):
        self.penyimpanan.simpan(NAMA_FILE_KARYAWAN, self.daftar_karyawan)

    def cari_berdasarkan_id(self, id_karyawan):
        """Mengembalikan karyawan, atau None jika tidak ditemukan."""
        for karyawan in self.daftar_karyawan:
            if karyawan.id_karyawan == id_karyawan:
                return karyawan
        return None

    def ambil_nama(self, id_karyawan):
        karyawan = self.cari_berdasarkan_id(id_karyawan)
        return "-" if karyawan is None else karyawan.nama

    def ambil_semua_urut_id(self):
        return sorted(self.daftar_karyawan, key=kunci_id_karyawan)

    def ambil_karyawan_aktif(self):
        daftar_aktif = []
        for karyawan in self.ambil_semua_urut_id():
            if karyawan.status_aktif:
                daftar_aktif.append(karyawan)
        return daftar_aktif

    def periksa_id_baru(self, id_karyawan):
        """Melempar ValueError jika ID Karyawan tidak boleh dipakai."""
        if id_karyawan == USERNAME_ADMIN:
            raise ValueError(f"ID Karyawan '{USERNAME_ADMIN}' tidak dapat dipakai (sudah dipakai akun admin).")
        if self.cari_berdasarkan_id(id_karyawan) is not None:
            raise ValueError(f"ID Karyawan {id_karyawan} sudah terdaftar.")

    def tambah(self, jenis, id_karyawan, nama, jabatan, gaji_pokok, tunjangan):
        self.periksa_id_baru(id_karyawan)
        self.daftar_karyawan.append(buat_karyawan(jenis, id_karyawan, nama, jabatan, gaji_pokok, tunjangan))
        self.simpan()

    def ubah(self, karyawan, nama, jabatan, gaji_pokok, tunjangan, status_aktif, jenis_baru):
        """Isian yang bernilai None tidak diubah."""
        karyawan.ubah_data(nama, jabatan, gaji_pokok, tunjangan, status_aktif)
        if jenis_baru is not None and jenis_baru != karyawan.nama_jenis():
            # Jenis berubah: buat objek dari class yang sesuai, data lain disalin
            karyawan_baru = buat_karyawan(jenis_baru, karyawan.id_karyawan, karyawan.nama, karyawan.jabatan,
                                          karyawan.gaji_pokok, karyawan.tunjangan, karyawan.status_aktif)
            self.daftar_karyawan[self.daftar_karyawan.index(karyawan)] = karyawan_baru
        self.simpan()

    def hapus(self, karyawan):
        self.daftar_karyawan.remove(karyawan)
        self.simpan()

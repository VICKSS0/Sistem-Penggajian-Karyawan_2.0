"""Class LayananAbsensi: aturan pengelolaan rekap absensi bulanan."""
from alat_umum import saring_data
from model.absensi import absensi_dari_dict
from pengaturan import NAMA_FILE_ABSENSI


class LayananAbsensi:
    def __init__(self, penyimpanan):
        self.penyimpanan = penyimpanan
        self.daftar_absensi = penyimpanan.muat(NAMA_FILE_ABSENSI, absensi_dari_dict)

    def simpan(self):
        self.penyimpanan.simpan(NAMA_FILE_ABSENSI, self.daftar_absensi)

    def cari_daftar(self, id_karyawan=None, bulan=None, tahun=None):
        """Contoh: cari_daftar(id_karyawan='K01') atau cari_daftar(bulan=1, tahun=2026)."""
        return saring_data(self.daftar_absensi, id_karyawan, bulan, tahun)

    def cari(self, id_karyawan, bulan, tahun):
        """Mengembalikan satu rekap absensi, atau None jika belum ada."""
        hasil = self.cari_daftar(id_karyawan, bulan, tahun)
        return hasil[0] if len(hasil) > 0 else None

    def simpan_rekap(self, absensi_baru):
        """Jika periode yang sama sudah ada, rekap lama diganti."""
        absensi_lama = self.cari(absensi_baru.id_karyawan, absensi_baru.bulan, absensi_baru.tahun)
        if absensi_lama is not None:
            self.daftar_absensi.remove(absensi_lama)
        self.daftar_absensi.append(absensi_baru)
        self.simpan()

    def hapus_milik_karyawan(self, id_karyawan):
        self.daftar_absensi = [a for a in self.daftar_absensi if a.id_karyawan != id_karyawan]
        self.simpan()

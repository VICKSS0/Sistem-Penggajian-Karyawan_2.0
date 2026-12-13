"""Class LayananPenggajian: proses penggajian bulanan dan riwayatnya."""
from alat_umum import saring_data
from model.penggajian import Penggajian, penggajian_dari_dict
from pengaturan import NAMA_FILE_PENGGAJIAN


class LayananPenggajian:
    def __init__(self, penyimpanan, layanan_karyawan, layanan_absensi):
        self.penyimpanan = penyimpanan
        self.layanan_karyawan = layanan_karyawan
        self.layanan_absensi = layanan_absensi
        self.daftar_penggajian = penyimpanan.muat(NAMA_FILE_PENGGAJIAN, penggajian_dari_dict)

    def simpan(self):
        self.penyimpanan.simpan(NAMA_FILE_PENGGAJIAN, self.daftar_penggajian)

    def cari_daftar(self, id_karyawan=None, bulan=None, tahun=None):
        return saring_data(self.daftar_penggajian, id_karyawan, bulan, tahun)

    def cari(self, id_karyawan, bulan, tahun):
        """Mengembalikan satu data penggajian, atau None jika belum ada."""
        hasil = self.cari_daftar(id_karyawan, bulan, tahun)
        return hasil[0] if len(hasil) > 0 else None

    def punya_riwayat(self, id_karyawan):
        return len(self.cari_daftar(id_karyawan=id_karyawan)) > 0

    def proses_bulanan(self, bulan, tahun):
        """Menggaji semua karyawan aktif pada periode tersebut.
        Mengembalikan (daftar_berhasil, daftar_dilewati); isi daftar_dilewati berupa (karyawan, alasan)."""
        daftar_berhasil = []
        daftar_dilewati = []
        for karyawan in self.layanan_karyawan.ambil_karyawan_aktif():
            absensi = self.layanan_absensi.cari(karyawan.id_karyawan, bulan, tahun)
            alasan = None
            if self.cari(karyawan.id_karyawan, bulan, tahun) is not None:
                alasan = "Sudah digaji pada periode ini"
            elif absensi is None:
                alasan = "Absensi periode ini belum diinput"
            else:
                # POLYMORPHISM: method yang sama dipanggil untuk semua karyawan; hasilnya mengikuti jenisnya
                tarif_alpha = karyawan.hitung_tarif_potongan_alpha()
                gaji = Penggajian(karyawan.id_karyawan, bulan, tahun, karyawan.gaji_pokok, karyawan.tunjangan,
                                  absensi.alpha, tarif_alpha)
                if gaji.gaji_bersih < 0:
                    alasan = "Gaji bersih negatif, periksa gaji dan absensi"

            if alasan is None:
                daftar_berhasil.append(gaji)
            else:
                daftar_dilewati.append((karyawan, alasan))

        if len(daftar_berhasil) > 0:
            self.daftar_penggajian.extend(daftar_berhasil)
            self.simpan()
        return daftar_berhasil, daftar_dilewati

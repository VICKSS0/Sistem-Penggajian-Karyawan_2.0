"""Class MenuPenggajian: menu admin untuk proses penggajian, slip gaji, dan riwayat."""
from alat_umum import JUDUL_KOLOM_GAJI, buat_baris_gaji, cetak_tabel, cetak_tabel_riwayat_gaji, nama_periode
from tampilan.alat_terminal import data_kosong, jalankan_menu, tanya_karyawan_terdaftar, tanya_periode
from colorama import Fore, init
init(autoreset=True)

class MenuPenggajian:
    def __init__(self, layanan_karyawan, layanan_penggajian):
        self.layanan_karyawan = layanan_karyawan
        self.layanan_penggajian = layanan_penggajian

    def jalankan(self):
        jalankan_menu("PENGGAJIAN", [
            ("Proses Penggajian Bulanan", self.proses_penggajian),
            ("Tampilkan Slip Gaji", self.tampilkan_slip_gaji),
            ("Riwayat Penggajian", self.riwayat_penggajian),
        ])

    def proses_penggajian(self):
        print("\n--- PROSES PENGGAJIAN BULANAN (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        bulan, tahun = tanya_periode()
        jumlah_aktif = len(self.layanan_karyawan.ambil_karyawan_aktif())
        if jumlah_aktif == 0:
            print(f"{Fore.RED}Tidak ada karyawan aktif yang dapat digaji.")
            return

        daftar_berhasil, daftar_dilewati = self.layanan_penggajian.proses_bulanan(bulan, tahun)
        if len(daftar_berhasil) > 0:
            print(f"\n{Fore.GREEN}Berhasil diproses untuk {nama_periode(bulan, tahun)}:")
            baris_tabel = []
            for gaji in daftar_berhasil:
                baris_tabel.append(buat_baris_gaji(gaji, self.layanan_karyawan.ambil_nama(gaji.id_karyawan)))
            cetak_tabel(JUDUL_KOLOM_GAJI, baris_tabel)
        if len(daftar_dilewati) > 0:
            print("\nDilewati:")
            baris_tabel = []
            for karyawan, alasan in daftar_dilewati:
                baris_tabel.append([karyawan.id_karyawan, karyawan.nama, alasan])
            cetak_tabel(["ID Karyawan", "Nama", "Alasan"], baris_tabel)

        jumlah_nonaktif = len(self.layanan_karyawan.daftar_karyawan) - jumlah_aktif
        if jumlah_nonaktif > 0:
            print(f"\nCatatan: {jumlah_nonaktif} karyawan nonaktif tidak ikut diproses.")

    def tampilkan_slip_gaji(self):
        print("\n--- TAMPILKAN SLIP GAJI (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_penggajian.daftar_penggajian, "penggajian"):
            return
        karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
        bulan, tahun = tanya_periode()
        gaji = self.layanan_penggajian.cari(karyawan.id_karyawan, bulan, tahun)
        if gaji is None:
            print(f"{Fore.RED}Belum ada penggajian untuk {karyawan.nama} pada {nama_periode(bulan, tahun)}.")
        else:
            gaji.tampilkan_slip_gaji(karyawan.nama, karyawan.jabatan)

    def riwayat_penggajian(self):
        print("\n--- RIWAYAT PENGGAJIAN (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_penggajian.daftar_penggajian, "penggajian"):
            return
        karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
        daftar_gaji = self.layanan_penggajian.cari_daftar(id_karyawan=karyawan.id_karyawan)
        if len(daftar_gaji) == 0:
            print(f"{Fore.RED}Karyawan {karyawan.nama} belum memiliki riwayat penggajian.")
            return
        print(f"\nRiwayat penggajian {karyawan.nama} ({karyawan.id_karyawan})")
        cetak_tabel_riwayat_gaji(daftar_gaji)

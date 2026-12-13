"""Class MenuAbsensi: menu admin untuk rekap absensi bulanan."""
from alat_umum import cetak_tabel_absensi
from model.absensi import Absensi
from tampilan.alat_terminal import (data_kosong, jalankan_menu, tanya_angka, tanya_karyawan_terdaftar,
                                    tanya_periode, tanya_pilihan, tanya_ya_tidak)
from colorama import Fore, init
init(autoreset=True)

class MenuAbsensi:
    def __init__(self, layanan_karyawan, layanan_absensi, layanan_penggajian):
        self.layanan_karyawan = layanan_karyawan
        self.layanan_absensi = layanan_absensi
        self.layanan_penggajian = layanan_penggajian

    def jalankan(self):
        jalankan_menu("REKAP ABSENSI", [
            ("Input Rekap Absensi", self.input_absensi),
            ("Tampilkan Rekap Absensi", self.tampilkan_absensi),
        ])

    def input_absensi(self):
        print("\n--- INPUT REKAP ABSENSI BULANAN (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
        print("Karyawan: " + karyawan.nama)
        bulan, tahun = tanya_periode()

        absensi_lama = self.layanan_absensi.cari(karyawan.id_karyawan, bulan, tahun)
        if absensi_lama is not None:
            if self.layanan_penggajian.cari(karyawan.id_karyawan, bulan, tahun) is not None:
                print(f"{Fore.RED}Absensi periode ini sudah dipakai untuk penggajian, tidak dapat diubah.")
                return
            print(f"{Fore.YELLOW}Absensi periode ini sudah ada:")
            absensi_lama.tampilkan_data()
            if not tanya_ya_tidak("Ganti dengan data baru? (y/n): "):
                print(f"{Fore.RED}Dibatalkan.")
                return

        hadir = tanya_angka("Jumlah hadir : ", "Jumlah hadir")
        izin = tanya_angka("Jumlah izin  : ", "Jumlah izin")
        sakit = tanya_angka("Jumlah sakit : ", "Jumlah sakit")
        alpha = tanya_angka("Jumlah alpha : ", "Jumlah alpha")
        try:
            absensi_baru = Absensi(karyawan.id_karyawan, bulan, tahun, hadir, izin, sakit, alpha)
        except ValueError as pesan_error:
            print(f"{Fore.RED}Absensi tidak disimpan. {pesan_error}")
            return
        self.layanan_absensi.simpan_rekap(absensi_baru)
        print(f"{Fore.GREEN}Rekap absensi berhasil disimpan.")

    def tampilkan_absensi(self):
        print("\n--- TAMPILKAN REKAP ABSENSI (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_absensi.daftar_absensi, "absensi"):
            return
        cara = tanya_pilihan("Tampilkan berdasarkan (1 = Karyawan, 2 = Periode): ", {"1": "karyawan", "2": "periode"})
        if cara == "karyawan":
            karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
            daftar_absensi = self.layanan_absensi.cari_daftar(id_karyawan=karyawan.id_karyawan)
        else:
            bulan, tahun = tanya_periode()
            daftar_absensi = self.layanan_absensi.cari_daftar(bulan=bulan, tahun=tahun)

        if len(daftar_absensi) == 0:
            print(f"{Fore.RED}Tidak ada data absensi untuk pilihan tersebut.")
        else:
            cetak_tabel_absensi(daftar_absensi)

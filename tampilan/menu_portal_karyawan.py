"""Class MenuPortalKaryawan: menu sudut pandang karyawan (user). Hanya melihat data miliknya sendiri."""
from alat_umum import cetak_tabel_absensi, cetak_tabel_riwayat_gaji, nama_periode
from tampilan.alat_terminal import data_kosong, jalankan_menu, tanya_periode
from colorama import Fore, init

init(autoreset=True)


class MenuPortalKaryawan:
    def __init__(self, layanan_absensi, layanan_penggajian):
        self.layanan_absensi = layanan_absensi
        self.layanan_penggajian = layanan_penggajian
        self.karyawan_login = None      # semua data diambil dari ID karyawan yang sedang login

    def jalankan(self, karyawan_login):
        self.karyawan_login = karyawan_login
        jalankan_menu(f"MENU KARYAWAN - {karyawan_login.nama}", [
            ("Data Diri Saya", self.lihat_data_diri),
            ("Rekap Absensi Saya", self.lihat_absensi),
            ("Slip Gaji Saya", self.lihat_slip_gaji),
            ("Riwayat Gaji Saya", self.lihat_riwayat_gaji),
        ], teks_keluar="Logout")
        self.karyawan_login = None

    def lihat_data_diri(self):
        print("\n--- DATA DIRI SAYA ---")
        self.karyawan_login.tampilkan_data()

    def lihat_absensi(self):
        print("\n--- REKAP ABSENSI SAYA ---")
        daftar_absensi = self.layanan_absensi.cari_daftar(id_karyawan=self.karyawan_login.id_karyawan)
        if not data_kosong(daftar_absensi, "absensi untuk Anda"):
            cetak_tabel_absensi(daftar_absensi)

    def lihat_slip_gaji(self):
        print("\n--- SLIP GAJI SAYA (ketik 'batal' untuk membatalkan) ---")
        bulan, tahun = tanya_periode()
        gaji = self.layanan_penggajian.cari(self.karyawan_login.id_karyawan, bulan, tahun)
        if gaji is None:
            print(f"{Fore.RED}Belum ada slip gaji untuk {nama_periode(bulan, tahun)}.")
        else:
            gaji.tampilkan_slip_gaji(self.karyawan_login.nama, self.karyawan_login.jabatan)

    def lihat_riwayat_gaji(self):
        print("\n--- RIWAYAT GAJI SAYA ---")
        daftar_gaji = self.layanan_penggajian.cari_daftar(id_karyawan=self.karyawan_login.id_karyawan)
        if not data_kosong(daftar_gaji, "riwayat gaji untuk Anda"):
            cetak_tabel_riwayat_gaji(daftar_gaji)

"""Class MenuAdmin: menu utama sudut pandang admin (akses penuh)."""
from tampilan.alat_terminal import jalankan_menu


class MenuAdmin:
    def __init__(self, menu_kelola_karyawan, menu_absensi, menu_penggajian, menu_laporan):
        self.menu_kelola_karyawan = menu_kelola_karyawan
        self.menu_absensi = menu_absensi
        self.menu_penggajian = menu_penggajian
        self.menu_laporan = menu_laporan

    def jalankan(self):
        jalankan_menu("MENU ADMIN", [
            ("Kelola Data Karyawan", self.menu_kelola_karyawan.jalankan),
            ("Rekap Absensi", self.menu_absensi.jalankan),
            ("Penggajian", self.menu_penggajian.jalankan),
            ("Laporan", self.menu_laporan.jalankan),
        ], teks_keluar="Logout")

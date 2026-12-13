"""Class MenuLaporan: menu admin untuk memilih laporan."""
from tampilan.alat_terminal import jalankan_menu, tanya_periode


class MenuLaporan:
    def __init__(self, laporan):
        self.laporan = laporan

    def jalankan(self):
        jalankan_menu("LAPORAN", [
            ("Laporan Data Karyawan", self.laporan.data_karyawan),
            ("Laporan Rekap Absensi", self.tampilkan_rekap_absensi),
            ("Laporan Penggajian Bulanan", self.tampilkan_penggajian_bulanan),
            ("Total Pengeluaran Gaji", self.laporan.total_pengeluaran_gaji),
        ])

    def tampilkan_rekap_absensi(self):
        bulan, tahun = tanya_periode()
        self.laporan.rekap_absensi(bulan, tahun)

    def tampilkan_penggajian_bulanan(self):
        bulan, tahun = tanya_periode()
        self.laporan.penggajian_bulanan(bulan, tahun)

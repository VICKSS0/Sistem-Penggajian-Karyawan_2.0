"""Class Laporan: menampilkan laporan ke terminal (hanya membaca data, tidak mengubahnya)."""
from alat_umum import (JUDUL_KOLOM_GAJI, buat_baris_gaji, cetak_tabel, kunci_periode,
                       nama_periode, rupiah)
from tampilan.alat_terminal import data_kosong
from colorama import Fore, init

init(autoreset=True)


class Laporan:
    def __init__(self, layanan_karyawan, layanan_absensi, layanan_penggajian):
        self.layanan_karyawan = layanan_karyawan
        self.layanan_absensi = layanan_absensi
        self.layanan_penggajian = layanan_penggajian

    def data_karyawan(self):
        print("\n--- LAPORAN DATA KARYAWAN ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        baris_tabel = []
        jumlah_aktif = 0
        for karyawan in self.layanan_karyawan.ambil_semua_urut_id():
            if karyawan.status_aktif:
                jumlah_aktif += 1
            baris_tabel.append([karyawan.id_karyawan, karyawan.nama, karyawan.jabatan, karyawan.nama_jenis(),
                                rupiah(karyawan.gaji_pokok), rupiah(karyawan.tunjangan),
                                "Aktif" if karyawan.status_aktif else "Nonaktif"])
        cetak_tabel(["ID Karyawan", "Nama", "Jabatan", "Jenis", "Gaji Pokok", "Tunjangan", "Keaktifan"], baris_tabel)
        jumlah_total = len(baris_tabel)
        print(f"\nTotal karyawan: {jumlah_total} (aktif: {jumlah_aktif}, nonaktif: {jumlah_total - jumlah_aktif})")

    def rekap_absensi(self, bulan, tahun):
        print("\n--- LAPORAN REKAP ABSENSI ---")
        if data_kosong(self.layanan_absensi.daftar_absensi, "absensi"):
            return
        daftar_absensi = self.layanan_absensi.cari_daftar(bulan=bulan, tahun=tahun)
        if len(daftar_absensi) == 0:
            print(f"{Fore.RED}Tidak ada data absensi pada {nama_periode(bulan, tahun)}.")
            return
        print(f"\nRekap absensi {nama_periode(bulan, tahun)}")
        baris_tabel = []
        for absensi in daftar_absensi:
            baris_tabel.append([absensi.id_karyawan, self.layanan_karyawan.ambil_nama(absensi.id_karyawan),
                                absensi.hadir, absensi.izin, absensi.sakit, absensi.alpha])
        cetak_tabel(["ID Karyawan", "Nama", "Hadir", "Izin", "Sakit", "Alpha"], baris_tabel)

    def penggajian_bulanan(self, bulan, tahun):
        print("\n--- LAPORAN PENGGAJIAN BULANAN ---")
        if data_kosong(self.layanan_penggajian.daftar_penggajian, "penggajian"):
            return
        daftar_gaji = self.layanan_penggajian.cari_daftar(bulan=bulan, tahun=tahun)
        if len(daftar_gaji) == 0:
            print(f"{Fore.RED}Tidak ada penggajian pada {nama_periode(bulan, tahun)}.")
            return
        print(f"\nRekap penggajian {nama_periode(bulan, tahun)}")
        baris_tabel = []
        total_gaji_bersih = 0
        for gaji in daftar_gaji:
            baris_tabel.append(buat_baris_gaji(gaji, self.layanan_karyawan.ambil_nama(gaji.id_karyawan)))
            total_gaji_bersih += gaji.gaji_bersih
        cetak_tabel(JUDUL_KOLOM_GAJI, baris_tabel)
        print(f"\nJumlah karyawan digaji : {len(daftar_gaji)}")
        print(f"Total gaji bersih      : {rupiah(total_gaji_bersih)}")

    def total_pengeluaran_gaji(self):
        print("\n--- TOTAL PENGELUARAN GAJI PERUSAHAAN ---")
        daftar_gaji = self.layanan_penggajian.daftar_penggajian
        if data_kosong(daftar_gaji, "penggajian"):
            return
        total_per_periode = {}          # kunci: (tahun, bulan)
        jumlah_per_periode = {}
        for gaji in sorted(daftar_gaji, key=kunci_periode):
            periode = (gaji.tahun, gaji.bulan)
            total_per_periode[periode] = total_per_periode.get(periode, 0) + gaji.gaji_bersih
            jumlah_per_periode[periode] = jumlah_per_periode.get(periode, 0) + 1

        baris_tabel = []
        total_keseluruhan = 0
        for periode in total_per_periode:
            baris_tabel.append([nama_periode(periode[1], periode[0]), jumlah_per_periode[periode],
                                rupiah(total_per_periode[periode])])
            total_keseluruhan += total_per_periode[periode]
        cetak_tabel(["Periode", "Jumlah Karyawan", "Total Gaji Bersih"], baris_tabel)
        print(f"\nTOTAL PENGELUARAN GAJI KESELURUHAN: {rupiah(total_keseluruhan)}")

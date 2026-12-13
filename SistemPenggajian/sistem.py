"""Class SistemPenggajian: merakit semua bagian aplikasi dan menjalankan layar login."""
from layanan.layanan_absensi import LayananAbsensi
from layanan.layanan_akun import LayananAkun
from layanan.layanan_karyawan import LayananKaryawan
from layanan.layanan_penggajian import LayananPenggajian
from layanan.penyimpanan_json import PenyimpananJSON
from pengaturan import (FOLDER_DATA, NAMA_FILE_ABSENSI, NAMA_FILE_AKUN, NAMA_FILE_KARYAWAN,
                        NAMA_FILE_PENGGAJIAN)
from tampilan.alat_terminal import bersihkan_layar
from tampilan.laporan import Laporan
from tampilan.menu_absensi import MenuAbsensi
from tampilan.menu_admin import MenuAdmin
from tampilan.menu_kelola_karyawan import MenuKelolaKaryawan
from tampilan.menu_laporan import MenuLaporan
from tampilan.menu_login import MenuLogin
from tampilan.menu_penggajian import MenuPenggajian
from tampilan.menu_portal_karyawan import MenuPortalKaryawan


class SistemPenggajian:
    def __init__(self):
        # 1. Penyimpanan: siapkan folder dan file JSON kosong jika belum ada
        penyimpanan = PenyimpananJSON(FOLDER_DATA)
        for nama_file in (NAMA_FILE_KARYAWAN, NAMA_FILE_ABSENSI, NAMA_FILE_PENGGAJIAN, NAMA_FILE_AKUN):
            penyimpanan.siapkan_file(nama_file)

        # 2. Layanan: aturan pengelolaan data (membaca data lama dari JSON)
        layanan_karyawan = LayananKaryawan(penyimpanan)
        layanan_absensi = LayananAbsensi(penyimpanan)
        layanan_penggajian = LayananPenggajian(penyimpanan, layanan_karyawan, layanan_absensi)
        layanan_akun = LayananAkun(penyimpanan)

        # 3. Tampilan sudut pandang ADMIN dan sudut pandang KARYAWAN
        laporan = Laporan(layanan_karyawan, layanan_absensi, layanan_penggajian)
        menu_admin = MenuAdmin(
            MenuKelolaKaryawan(layanan_karyawan, layanan_absensi, layanan_penggajian, layanan_akun),
            MenuAbsensi(layanan_karyawan, layanan_absensi, layanan_penggajian),
            MenuPenggajian(layanan_karyawan, layanan_penggajian),
            MenuLaporan(laporan))
        menu_portal_karyawan = MenuPortalKaryawan(layanan_absensi, layanan_penggajian)

        # 4. Layar login mengarahkan ke menu admin atau menu karyawan
        self.menu_login = MenuLogin(layanan_karyawan, layanan_akun, menu_admin, menu_portal_karyawan)

    def menu_utama(self):
        self.menu_login.jalankan()
        bersihkan_layar()
        print("Terima kasih. Data sudah tersimpan di folder data.")

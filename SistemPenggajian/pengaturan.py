"""Pengaturan aplikasi SIPEGA."""
import os

FOLDER_DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")   # dibuat otomatis
NAMA_FILE_KARYAWAN = "karyawan.json"
NAMA_FILE_ABSENSI = "absensi.json"
NAMA_FILE_PENGGAJIAN = "penggajian.json"
NAMA_FILE_AKUN = "akun_karyawan.json"       # password karyawan (sudah di-hash)

# ASUMSI (dapat diubah): tarif potongan untuk 1 hari alpha
TARIF_ALPHA_KARYAWAN_TETAP = 50000          # karyawan Tetap: tarif tetap
JUMLAH_HARI_GAJI_KONTRAK = 30               # karyawan Kontrak: gaji pokok dibagi 30

# ASUMSI: akun admin bawaan
USERNAME_ADMIN = "admin"
PASSWORD_ADMIN = "admin123"
JUMLAH_PERCOBAAN_LOGIN = 3
PANJANG_MINIMAL_PASSWORD = 6

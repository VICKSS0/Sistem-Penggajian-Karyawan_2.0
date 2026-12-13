"""
SIPEGA - Sistem Penggajian Karyawan
Proyek Akhir Pemrograman Berorientasi Objek (PBO)

Cara menjalankan:  python main.py
Folder "data" dan file JSON dibuat otomatis oleh program.
"""
from sistem import SistemPenggajian


def main():
    sistem = SistemPenggajian()
    try:
        sistem.menu_utama()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan. Data yang sudah disimpan tetap aman.")


if __name__ == "__main__":
    main()

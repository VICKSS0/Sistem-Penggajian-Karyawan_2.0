"""Alat bantu terminal: bertanya (dengan validasi), meminta password, dan menjalankan menu."""
import os
import sys
from getpass import getpass
from colorama import Fore, init

init(autoreset=True)


class InputDibatalkan(Exception):
    """Dilempar saat pengguna mengetik 'batal'. Ditangkap oleh jalankan_menu()."""


def bersihkan_layar():
    """Membersihkan terminal: perintah 'cls' di Windows, 'clear' di Linux / macOS."""
    if sys.stdout.isatty():                 # lewati jika output bukan terminal
        os.system("cls" if os.name == "nt" else "clear")


def jeda():
    """Menahan layar agar hasil sempat dibaca sebelum dibersihkan."""
    input("\nTekan Enter untuk melanjutkan...")


_menu_baru_ditutup = False                  # True jika aksi terakhir adalah submenu yang baru ditutup


def baca_jawaban(pertanyaan):
    jawaban = input(pertanyaan).strip()
    if jawaban.lower() == "batal":
        raise InputDibatalkan()
    return jawaban


def tanya_teks(pertanyaan, nama_isian, boleh_kosong=False):
    """Bertanya sampai tidak kosong. Jika boleh_kosong, Enter kosong menghasilkan None."""
    while True:
        jawaban = baca_jawaban(pertanyaan)
        if jawaban == "" and boleh_kosong:
            return None
        if jawaban != "":
            return jawaban
        print(f"  {Fore.RED}Kesalahan: {nama_isian} tidak boleh kosong.")


def tanya_angka(pertanyaan, nama_isian, boleh_kosong=False):
    """Bertanya sampai jawabannya angka bulat tidak negatif."""
    while True:
        jawaban = baca_jawaban(pertanyaan)
        if jawaban == "" and boleh_kosong:
            return None
        if jawaban.startswith("-"):
            print(f"  {Fore.RED}Kesalahan: {nama_isian} tidak boleh negatif.")
        elif jawaban.isascii() and jawaban.isdecimal():
            return int(jawaban)
        else:
            print(f"  {Fore.RED}Kesalahan: {nama_isian} harus berupa angka bulat tanpa titik/koma, contoh: 5000000.")


def tanya_angka_dalam_rentang(pertanyaan, nama_isian, nilai_terkecil, nilai_terbesar):
    while True:
        jawaban = baca_jawaban(pertanyaan)
        if jawaban.isascii() and jawaban.isdecimal() and nilai_terkecil <= int(jawaban) <= nilai_terbesar:
            return int(jawaban)
        print(f"  {Fore.RED}Kesalahan: {nama_isian} tidak valid. Masukkan angka {nilai_terkecil} sampai {nilai_terbesar}.")


def tanya_periode():
    """Mengembalikan (bulan, tahun)."""
    bulan = tanya_angka_dalam_rentang("Bulan (1-12) : ", "Bulan", 1, 12)
    tahun = tanya_angka_dalam_rentang("Tahun        : ", "Tahun", 2000, 2100)
    return bulan, tahun


def tanya_pilihan(pertanyaan, pilihan_valid, boleh_kosong=False):
    """pilihan_valid berupa dictionary, contoh {"1": "Tetap", "2": "Kontrak"}; mengembalikan nilainya."""
    while True:
        jawaban = baca_jawaban(pertanyaan)
        if jawaban == "" and boleh_kosong:
            return None
        if jawaban in pilihan_valid:
            return pilihan_valid[jawaban]
        print(f"  {Fore.RED}Kesalahan: Pilihan tidak valid.")


def tanya_ya_tidak(pertanyaan):
    return input(pertanyaan).strip().lower() == "y"


def tanya_password(pertanyaan):
    """Ketikan password ditampilkan sebagai bintang (*) di layar."""
    if not sys.stdin.isatty():
        return getpass(pertanyaan)          # bukan terminal interaktif: pakai cara biasa

    sys.stdout.write(pertanyaan)
    sys.stdout.flush()
    karakter_password = []

    if os.name == "nt":                     # Windows
        import msvcrt
        while True:
            karakter = msvcrt.getwch()
            if karakter in ("\r", "\n"):
                break
            if karakter == "\003":          # Ctrl+C
                raise KeyboardInterrupt
            if karakter in ("\x00", "\xe0"):  # tombol khusus (panah, F1, dst.): abaikan
                msvcrt.getwch()
            elif karakter == "\b":
                if karakter_password:
                    karakter_password.pop()
                    sys.stdout.write("\b \b")
                    sys.stdout.flush()
            else:
                karakter_password.append(karakter)
                sys.stdout.write("*")
                sys.stdout.flush()
    else:                                   # Linux / macOS
        import termios
        import tty
        fd = sys.stdin.fileno()
        pengaturan_lama = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            while True:
                karakter = sys.stdin.read(1)
                if karakter in ("\r", "\n"):
                    break
                if karakter == "\x03":      # Ctrl+C
                    raise KeyboardInterrupt
                if karakter == "\x04" and not karakter_password:   # Ctrl+D
                    raise EOFError
                if karakter in ("\x7f", "\b"):
                    if karakter_password:
                        karakter_password.pop()
                        sys.stdout.write("\b \b")
                        sys.stdout.flush()
                elif karakter == "\x1b":    # tombol khusus (panah, dst.): abaikan
                    sys.stdin.read(2)
                elif karakter.isprintable():
                    karakter_password.append(karakter)
                    sys.stdout.write("*")
                    sys.stdout.flush()
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, pengaturan_lama)

    sys.stdout.write("\n")
    sys.stdout.flush()
    return "".join(karakter_password)


def tanya_karyawan_terdaftar(layanan_karyawan):
    """Bertanya ID Karyawan sampai ditemukan, lalu mengembalikan objek karyawan."""
    while True:
        id_karyawan = tanya_teks("ID Karyawan  : ", "ID Karyawan")
        karyawan = layanan_karyawan.cari_berdasarkan_id(id_karyawan)
        if karyawan is not None:
            return karyawan
        print(f"  {Fore.RED}Kesalahan: Karyawan dengan ID {id_karyawan} tidak ditemukan.")


def data_kosong(daftar_data, nama_data):
    """Mengembalikan True (sambil menampilkan pesan) jika daftar masih kosong."""
    if len(daftar_data) > 0:
        return False
    print(f"{Fore.RED}Belum ada data {nama_data}.")
    return True


def jalankan_menu(judul, daftar_pilihan, teks_keluar="Kembali"):
    """daftar_pilihan berisi pasangan (nama pilihan, method yang dijalankan). Dipakai oleh semua menu."""
    global _menu_baru_ditutup
    nomor_keluar = len(daftar_pilihan) + 1
    pesan = ""
    while True:
        bersihkan_layar()
        print(f"\n==========================================\n  {judul}\n==========================================")
        nomor = 1
        for pilihan in daftar_pilihan:
            print(f"  {nomor}. {pilihan[0]}")        # pilihan[0] = nama, pilihan[1] = method yang dijalankan
            nomor += 1
        print(f"  {nomor_keluar}. {teks_keluar}")
        if pesan:
            print(pesan)
            pesan = ""

        jawaban = input(f"Pilih menu (1-{nomor_keluar}): ").strip()
        if jawaban == str(nomor_keluar):
            _menu_baru_ditutup = True
            return
        if jawaban.isascii() and jawaban.isdigit() and 1 <= int(jawaban) <= len(daftar_pilihan):
            bersihkan_layar()
            _menu_baru_ditutup = False
            try:
                daftar_pilihan[int(jawaban) - 1][1]()
            except InputDibatalkan:
                print(f"{Fore.RED}Dibatalkan.")
            if not _menu_baru_ditutup:      # kembali dari submenu tidak perlu jeda
                jeda()
            _menu_baru_ditutup = False
        else:
            pesan = f"{Fore.RED}Pilihan tidak valid. Masukkan angka 1 sampai {nomor_keluar}."

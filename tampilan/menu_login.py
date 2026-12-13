"""Class MenuLogin: layar awal. Satu login (username + password) untuk admin dan karyawan."""
from pengaturan import JUMLAH_PERCOBAAN_LOGIN, USERNAME_ADMIN
from tampilan.alat_terminal import InputDibatalkan, jalankan_menu, jeda, tanya_password, tanya_teks
from colorama import Fore, init

init(autoreset=True)


class MenuLogin:
    def __init__(self, layanan_karyawan, layanan_akun, menu_admin, menu_portal_karyawan):
        self.layanan_karyawan = layanan_karyawan
        self.layanan_akun = layanan_akun
        self.menu_admin = menu_admin
        self.menu_portal_karyawan = menu_portal_karyawan

    def jalankan(self):
        jalankan_menu("SIPEGA - SISTEM PENGGAJIAN KARYAWAN", [("Login", self.login)], teks_keluar="Keluar")

    def login(self):
        """Username 'admin' masuk sebagai admin; username lain dianggap ID Karyawan."""
        print("\n--- LOGIN ===ketik 'batal' pada username untuk membatalkan=== ---")
        username = tanya_teks("Username : ", "Username")
        adalah_admin = username == USERNAME_ADMIN
        karyawan = None if adalah_admin else self.layanan_karyawan.cari_berdasarkan_id(username)
        if not adalah_admin and karyawan is None:
            print(f"{Fore.RED}Username tidak terdaftar. Hubungi admin.")
            return

        if karyawan is not None and not self.layanan_akun.sudah_punya_akun(username):
            print(f"{Fore.YELLOW}Halo {karyawan.nama}. Ini login pertama Anda, silakan buat password.")
            self.buat_password_pertama(username)
            print(f"{Fore.GREEN}Password berhasil dibuat.")
        elif not self.password_benar(username):
            print(f"{Fore.RED}Terlalu banyak percobaan gagal. Kembali ke menu awal.")
            return

        if adalah_admin:
            print(f"{Fore.GREEN}Login berhasil. Selamat datang, Admin.")
            jeda()
            self.menu_admin.jalankan()
        else:
            print(f"{Fore.GREEN}Login berhasil. Selamat datang, {karyawan.nama}.")
            jeda()
            self.menu_portal_karyawan.jalankan(karyawan)

    def password_benar(self, username):

        for percobaan in range(1, JUMLAH_PERCOBAAN_LOGIN + 1):
            if self.layanan_akun.password_benar(username, tanya_password("Password : ")):
                return True
            print(f"  {Fore.RED}Password salah (percobaan {percobaan} dari {JUMLAH_PERCOBAAN_LOGIN}).")
        return False

    def buat_password_pertama(self, id_karyawan):
        while True:
            password = tanya_password(f"{Fore.YELLOW}Buat password (minimal 6 karakter, kosongkan untuk batal): ")
            if password == "":
                raise InputDibatalkan()
            if password != tanya_password(f"{Fore.YELLOW}Ulangi password : "):
                print(f"  {Fore.RED}Kesalahan: Password dan pengulangannya tidak sama.")
                continue
            try:
                self.layanan_akun.buat_akun(id_karyawan, password)
                return
            except ValueError as pesan_error:
                print(f"  {Fore.RED}Kesalahan: {pesan_error}")

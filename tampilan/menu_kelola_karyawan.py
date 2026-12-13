from tampilan.alat_terminal import (data_kosong, jalankan_menu, tanya_angka, tanya_karyawan_terdaftar,
                                    tanya_pilihan, tanya_teks, tanya_ya_tidak)
from colorama import Fore, init
init(autoreset=True)

PILIHAN_JENIS = {"1": "Tetap", "2": "Kontrak"}
PILIHAN_KEAKTIFAN = {"1": True, "2": False}


class MenuKelolaKaryawan:
    def __init__(self, layanan_karyawan, layanan_absensi, layanan_penggajian, layanan_akun):
        self.layanan_karyawan = layanan_karyawan
        self.layanan_absensi = layanan_absensi
        self.layanan_penggajian = layanan_penggajian
        self.layanan_akun = layanan_akun

    def jalankan(self):
        jalankan_menu("KELOLA DATA KARYAWAN", [
            ("Tambah Karyawan", self.tambah_karyawan),
            ("Tampilkan Karyawan", self.tampilkan_karyawan),
            ("Cari Karyawan", self.cari_karyawan),
            ("Ubah Data Karyawan", self.ubah_karyawan),
            ("Hapus Karyawan", self.hapus_karyawan),
            ("Reset Password Karyawan", self.reset_password),
        ])

    def tanya_id_baru(self):
        while True:
            id_karyawan = tanya_teks("ID Karyawan : ", "ID Karyawan")
            try:
                self.layanan_karyawan.periksa_id_baru(id_karyawan)
                return id_karyawan
            except ValueError as pesan_error:
                print(f"  {Fore.RED}Kesalahan: {pesan_error}")

    def tambah_karyawan(self):
        print("\n--- TAMBAH KARYAWAN (ketik 'batal' untuk membatalkan) ---")
        jenis = tanya_pilihan("Jenis karyawan (1 = Tetap, 2 = Kontrak): ", PILIHAN_JENIS)
        id_karyawan = self.tanya_id_baru()
        nama = tanya_teks("Nama        : ", "Nama")
        jabatan = tanya_teks("Jabatan     : ", "Jabatan")
        gaji_pokok = tanya_angka("Gaji pokok  : ", "Gaji pokok")
        tunjangan = tanya_angka("Tunjangan   : ", "Tunjangan")
        self.layanan_karyawan.tambah(jenis, id_karyawan, nama, jabatan, gaji_pokok, tunjangan)
        print(f"{Fore.GREEN}Karyawan berhasil ditambahkan (status: Aktif).")

    def tampilkan_karyawan(self):
        print("\n--- DATA KARYAWAN ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        for karyawan in self.layanan_karyawan.ambil_semua_urut_id():
            karyawan.tampilkan_data()
            print("  " + "-" * 30)

    def cari_karyawan(self):
        print("\n--- CARI KARYAWAN (ketik 'batal' untuk membatalkan) ---")
        if not data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            tanya_karyawan_terdaftar(self.layanan_karyawan).tampilkan_data()

    def ubah_karyawan(self):
        print("\n--- UBAH DATA KARYAWAN (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
        print("Data saat ini:")
        karyawan.tampilkan_data()
        print("Tekan Enter untuk tidak mengubah. ID Karyawan tidak dapat diubah.")

        nama = tanya_teks("Nama baru       : ", "Nama", boleh_kosong=True)
        jabatan = tanya_teks("Jabatan baru    : ", "Jabatan", boleh_kosong=True)
        gaji_pokok = tanya_angka("Gaji pokok baru : ", "Gaji pokok", boleh_kosong=True)
        tunjangan = tanya_angka("Tunjangan baru  : ", "Tunjangan", boleh_kosong=True)
        status_aktif = tanya_pilihan("Keaktifan (1 = Aktif, 2 = Nonaktif): ", PILIHAN_KEAKTIFAN, boleh_kosong=True)
        jenis_baru = tanya_pilihan("Jenis (1 = Tetap, 2 = Kontrak): ", PILIHAN_JENIS, boleh_kosong=True)
        self.layanan_karyawan.ubah(karyawan, nama, jabatan, gaji_pokok, tunjangan, status_aktif, jenis_baru)
        print(f"{Fore.GREEN}Data karyawan berhasil diperbarui. Riwayat penggajian lama tidak berubah.")

    def hapus_karyawan(self):
        print("\n--- HAPUS KARYAWAN (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
        if self.layanan_penggajian.punya_riwayat(karyawan.id_karyawan):    # riwayat gaji tidak boleh rusak
            print(f"{Fore.RED}Karyawan ini punya riwayat penggajian, jadi TIDAK dapat dihapus agar riwayat tidak rusak.")
            print(f"{Fore.RED}Gunakan menu Ubah Data Karyawan untuk mengubah keaktifan menjadi Nonaktif.")
            return

        jumlah_absensi = len(self.layanan_absensi.cari_daftar(id_karyawan=karyawan.id_karyawan))
        karyawan.tampilkan_data()
        pertanyaan = "Yakin hapus karyawan ini"
        if jumlah_absensi > 0:
            pertanyaan += f" beserta {jumlah_absensi} rekap absensinya"
        if not tanya_ya_tidak(pertanyaan + "? (y/n): "):
            print(f"{Fore.RED}Penghapusan dibatalkan.")
            return
        self.layanan_karyawan.hapus(karyawan)
        self.layanan_absensi.hapus_milik_karyawan(karyawan.id_karyawan)
        self.layanan_akun.hapus_akun(karyawan.id_karyawan)
        print(f"{Fore.GREEN}Karyawan berhasil dihapus.")

    def reset_password(self):
        print("\n--- RESET PASSWORD KARYAWAN (ketik 'batal' untuk membatalkan) ---")
        if data_kosong(self.layanan_karyawan.daftar_karyawan, "karyawan"):
            return
        karyawan = tanya_karyawan_terdaftar(self.layanan_karyawan)
        if not self.layanan_akun.sudah_punya_akun(karyawan.id_karyawan):
            print(f"{Fore.RED}{karyawan.nama} belum pernah membuat password, jadi tidak perlu direset.")
        elif tanya_ya_tidak(f"Reset password {karyawan.nama}? (y/n): "):
            self.layanan_akun.hapus_akun(karyawan.id_karyawan)
            print(f"{Fore.GREEN}Password direset. Karyawan akan membuat password baru saat login berikutnya.")
        else:
            print(f"{Fore.RED}Reset dibatalkan.")

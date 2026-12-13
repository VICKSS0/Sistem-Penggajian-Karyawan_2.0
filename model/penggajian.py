"""Class Penggajian: hasil perhitungan gaji satu karyawan untuk satu bulan."""
from alat_umum import nama_periode, rupiah


class Penggajian:
    """Gaji pokok, tunjangan, dan tarif alpha disalin saat gaji diproses (snapshot),
    sehingga riwayat lama tidak berubah walau data karyawan diubah kemudian."""

    def __init__(self, id_karyawan, bulan, tahun, gaji_pokok, tunjangan, jumlah_alpha,
                 tarif_potongan_alpha, total_potongan=None, gaji_bersih=None):
        for nilai in (bulan, tahun, gaji_pokok, tunjangan, jumlah_alpha, tarif_potongan_alpha):
            if not isinstance(nilai, int) or isinstance(nilai, bool) or nilai < 0:
                raise ValueError("Data penggajian harus berupa angka bulat tidak negatif.")
        for nilai in (total_potongan, gaji_bersih):
            if nilai is not None and (not isinstance(nilai, int) or isinstance(nilai, bool)):
                raise ValueError("Data penggajian harus berupa angka bulat.")

        # ENCAPSULATION: private dan hanya bisa dibaca, karena riwayat gaji tidak boleh diubah
        self.__id_karyawan = id_karyawan
        self.__bulan = bulan
        self.__tahun = tahun
        self.__gaji_pokok = gaji_pokok
        self.__tunjangan = tunjangan
        self.__jumlah_alpha = jumlah_alpha
        self.__tarif_potongan_alpha = tarif_potongan_alpha
        # Data baru dihitung otomatis; data dari file JSON memakai nilai yang tersimpan
        self.__total_potongan = self.hitung_potongan() if total_potongan is None else total_potongan
        self.__gaji_bersih = self.hitung_gaji_bersih() if gaji_bersih is None else gaji_bersih

    @property
    def id_karyawan(self): return self.__id_karyawan
    @property
    def bulan(self): return self.__bulan
    @property
    def tahun(self): return self.__tahun
    @property
    def gaji_pokok(self): return self.__gaji_pokok
    @property
    def tunjangan(self): return self.__tunjangan
    @property
    def jumlah_alpha(self): return self.__jumlah_alpha
    @property
    def tarif_potongan_alpha(self): return self.__tarif_potongan_alpha
    @property
    def total_potongan(self): return self.__total_potongan
    @property
    def gaji_bersih(self): return self.__gaji_bersih

    def hitung_potongan(self):
        return self.jumlah_alpha * self.tarif_potongan_alpha                # alpha x tarif per hari

    def hitung_gaji_bersih(self):
        return self.gaji_pokok + self.tunjangan - self.total_potongan       # pokok + tunjangan - potongan

    def tampilkan_slip_gaji(self, nama, jabatan):
        garis = "=" * 42
        print(f"\n{garis}\n{'SLIP GAJI':^42}\n{garis}")
        for label, isi in [("Periode", nama_periode(self.bulan, self.tahun)), ("ID Karyawan", self.id_karyawan),
                           ("Nama", nama), ("Jabatan", jabatan)]:
            print(f"{label:<16}: {isi}")
        print("-" * 42)
        for label, isi in [("Gaji Pokok", rupiah(self.gaji_pokok)), ("Tunjangan", rupiah(self.tunjangan)),
                           ("Jumlah Alpha", f"{self.jumlah_alpha} hari"),
                           ("Tarif per Alpha", rupiah(self.tarif_potongan_alpha)),
                           ("Potongan Alpha", f"{rupiah(self.total_potongan)} "
                                              f"({self.jumlah_alpha} x {rupiah(self.tarif_potongan_alpha)})")]:
            print(f"{label:<16}: {isi}")
        print("-" * 42)
        print(f"{'GAJI BERSIH':<16}: {rupiah(self.gaji_bersih)}")
        print(f"  = {rupiah(self.gaji_pokok)} + {rupiah(self.tunjangan)} - {rupiah(self.total_potongan)}\n{garis}")

    def ke_dict(self):
        return {"id_karyawan": self.id_karyawan, "bulan": self.bulan, "tahun": self.tahun,
                "gaji_pokok": self.gaji_pokok, "tunjangan": self.tunjangan,
                "jumlah_alpha": self.jumlah_alpha, "tarif_potongan_alpha": self.tarif_potongan_alpha,
                "total_potongan": self.total_potongan, "gaji_bersih": self.gaji_bersih}


def penggajian_dari_dict(data):
    return Penggajian(data["id_karyawan"], data["bulan"], data["tahun"], data["gaji_pokok"],
                      data["tunjangan"], data["jumlah_alpha"], data["tarif_potongan_alpha"],
                      data["total_potongan"], data["gaji_bersih"])

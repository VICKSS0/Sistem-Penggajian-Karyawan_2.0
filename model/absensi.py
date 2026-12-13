"""Class Absensi: rekap absensi satu karyawan untuk satu bulan."""
import calendar

from alat_umum import nama_periode


class Absensi:
    def __init__(self, id_karyawan, bulan, tahun, hadir, izin, sakit, alpha):
        for nilai in (bulan, tahun, hadir, izin, sakit, alpha):
            if not isinstance(nilai, int) or isinstance(nilai, bool):
                raise ValueError("Data absensi harus berupa angka bulat.")
        if not isinstance(id_karyawan, str) or id_karyawan.strip() == "":
            raise ValueError("ID Karyawan tidak boleh kosong.")
        if bulan < 1 or bulan > 12:
            raise ValueError("Bulan harus 1 sampai 12.")
        if tahun < 2000 or tahun > 2100:
            raise ValueError("Tahun harus antara 2000 sampai 2100.")
        if min(hadir, izin, sakit, alpha) < 0:
            raise ValueError("Jumlah absensi tidak boleh negatif.")
        total_hari = hadir + izin + sakit + alpha
        hari_dalam_bulan = calendar.monthrange(tahun, bulan)[1]
        if total_hari == 0:
            raise ValueError("Rekap absensi tidak boleh kosong semua (total 0 hari).")
        if total_hari > hari_dalam_bulan:
            raise ValueError(f"Total hari ({total_hari}) melebihi jumlah hari pada "
                             f"{nama_periode(bulan, tahun)} ({hari_dalam_bulan} hari).")

        # ENCAPSULATION: private dan hanya bisa dibaca, jadi rekap yang valid tidak bisa dirusak dari luar
        self.__id_karyawan = id_karyawan.strip()
        self.__bulan = bulan
        self.__tahun = tahun
        self.__hadir = hadir
        self.__izin = izin
        self.__sakit = sakit
        self.__alpha = alpha

    @property
    def id_karyawan(self): return self.__id_karyawan
    @property
    def bulan(self): return self.__bulan
    @property
    def tahun(self): return self.__tahun
    @property
    def hadir(self): return self.__hadir
    @property
    def izin(self): return self.__izin
    @property
    def sakit(self): return self.__sakit
    @property
    def alpha(self): return self.__alpha

    def tampilkan_data(self):
        print(f"  ID Karyawan: {self.id_karyawan} | Periode: {nama_periode(self.bulan, self.tahun)}")
        print(f"  Hadir: {self.hadir} | Izin: {self.izin} | Sakit: {self.sakit} | Alpha: {self.alpha}")

    def ke_dict(self):
        return {"id_karyawan": self.id_karyawan, "bulan": self.bulan, "tahun": self.tahun, "hadir": self.hadir,
                "izin": self.izin, "sakit": self.sakit, "alpha": self.alpha}


def absensi_dari_dict(data):
    return Absensi(data["id_karyawan"], data["bulan"], data["tahun"], data["hadir"],
                   data["izin"], data["sakit"], data["alpha"])

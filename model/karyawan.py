"""Class Karyawan (induk, abstract), KaryawanTetap, dan KaryawanKontrak."""
from abc import ABC, abstractmethod

from alat_umum import rupiah
from pengaturan import JUMLAH_HARI_GAJI_KONTRAK, TARIF_ALPHA_KARYAWAN_TETAP


def periksa_teks_wajib(nilai, nama_isian):
    if not isinstance(nilai, str) or nilai.strip() == "":
        raise ValueError(f"{nama_isian} tidak boleh kosong.")
    return nilai.strip()


def periksa_uang(nilai, nama_isian):
    if not isinstance(nilai, int) or isinstance(nilai, bool):
        raise ValueError(f"{nama_isian} harus berupa angka bulat.")
    if nilai < 0:
        raise ValueError(f"{nama_isian} tidak boleh negatif.")
    return nilai


# ====================================
# CLASS KARYAWAN (INDUK, ABSTRACT)
# ====================================
class Karyawan(ABC):
    """Tidak bisa dibuat langsung; harus lewat KaryawanTetap atau KaryawanKontrak."""

    def __init__(self, id_karyawan, nama, jabatan, gaji_pokok, tunjangan, status_aktif=True):
        # ENCAPSULATION: atribut private (__) diakses lewat property. id_karyawan tanpa setter (tidak bisa diubah).
        self.__id_karyawan = periksa_teks_wajib(id_karyawan, "ID Karyawan")
        self.nama = nama
        self.jabatan = jabatan
        self.gaji_pokok = gaji_pokok
        self.tunjangan = tunjangan
        self.status_aktif = status_aktif

    @property
    def id_karyawan(self): return self.__id_karyawan

    @property
    def nama(self): return self.__nama
    @nama.setter
    def nama(self, nilai): self.__nama = periksa_teks_wajib(nilai, "Nama")

    @property
    def jabatan(self): return self.__jabatan
    @jabatan.setter
    def jabatan(self, nilai): self.__jabatan = periksa_teks_wajib(nilai, "Jabatan")

    @property
    def gaji_pokok(self): return self.__gaji_pokok
    @gaji_pokok.setter
    def gaji_pokok(self, nilai): self.__gaji_pokok = periksa_uang(nilai, "Gaji pokok")

    @property
    def tunjangan(self): return self.__tunjangan
    @tunjangan.setter
    def tunjangan(self, nilai): self.__tunjangan = periksa_uang(nilai, "Tunjangan")

    @property
    def status_aktif(self): return self.__status_aktif
    @status_aktif.setter
    def status_aktif(self, nilai):
        if not isinstance(nilai, bool):
            raise ValueError("Status keaktifan harus berupa True (aktif) atau False (nonaktif).")
        self.__status_aktif = nilai

    # ABSTRACTION: dua method ini wajib diisi class turunan
    @abstractmethod
    def nama_jenis(self):
        """'Tetap' atau 'Kontrak'."""

    @abstractmethod
    def hitung_tarif_potongan_alpha(self):
        """Potongan gaji untuk 1 hari alpha (aturannya berbeda tiap jenis karyawan)."""

    def hitung_gaji(self):
        return self.gaji_pokok + self.tunjangan            # gaji sebelum potongan

    def ubah_data(self, nama=None, jabatan=None, gaji_pokok=None, tunjangan=None, status_aktif=None):
        """Isian yang bernilai None tidak diubah."""
        if nama is not None:
            self.nama = nama
        if jabatan is not None:
            self.jabatan = jabatan
        if gaji_pokok is not None:
            self.gaji_pokok = gaji_pokok
        if tunjangan is not None:
            self.tunjangan = tunjangan
        if status_aktif is not None:
            self.status_aktif = status_aktif

    def tampilkan_data(self):
        keaktifan = "Aktif" if self.status_aktif else "Nonaktif"
        for label, isi in [("ID Karyawan", self.id_karyawan), ("Nama", self.nama), ("Jabatan", self.jabatan),
                           ("Jenis", self.nama_jenis()), ("Gaji Pokok", rupiah(self.gaji_pokok)),
                           ("Tunjangan", rupiah(self.tunjangan)), ("Gaji Kotor", rupiah(self.hitung_gaji())),
                           ("Keaktifan", keaktifan)]:
            print(f"  {label:<12}: {isi}")

    def ke_dict(self):
        return {"id_karyawan": self.id_karyawan, "nama": self.nama, "jabatan": self.jabatan,
                "gaji_pokok": self.gaji_pokok, "tunjangan": self.tunjangan,
                "status": self.nama_jenis(), "status_aktif": self.status_aktif}


# ====================================
# CLASS KARYAWAN TETAP & KARYAWAN KONTRAK (TURUNAN)
# ====================================
class KaryawanTetap(Karyawan):
    def nama_jenis(self):
        return "Tetap"

    def hitung_tarif_potongan_alpha(self):
        return TARIF_ALPHA_KARYAWAN_TETAP


class KaryawanKontrak(Karyawan):
    def nama_jenis(self):
        return "Kontrak"

    def hitung_tarif_potongan_alpha(self):
        return self.gaji_pokok // JUMLAH_HARI_GAJI_KONTRAK


def buat_karyawan(jenis, id_karyawan, nama, jabatan, gaji_pokok, tunjangan, status_aktif=True):
    """Memilih class yang sesuai dengan jenis karyawan."""
    if jenis == "Tetap":
        return KaryawanTetap(id_karyawan, nama, jabatan, gaji_pokok, tunjangan, status_aktif)
    if jenis == "Kontrak":
        return KaryawanKontrak(id_karyawan, nama, jabatan, gaji_pokok, tunjangan, status_aktif)
    raise ValueError(f"Jenis karyawan tidak dikenal: {jenis}")


def karyawan_dari_dict(data):
    return buat_karyawan(data["status"], data["id_karyawan"], data["nama"], data["jabatan"],
                         data["gaji_pokok"], data["tunjangan"], data["status_aktif"])

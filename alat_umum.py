"""Fungsi bantu umum: format tulisan, tabel, dan penyaringan data."""

NAMA_BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
              "Agustus", "September", "Oktober", "November", "Desember"]
JUDUL_KOLOM_GAJI = ["ID Karyawan", "Nama", "Gaji Pokok", "Tunjangan", "Alpha", "Potongan", "Gaji Bersih"]


def rupiah(jumlah):
    return "Rp" + f"{jumlah:,}".replace(",", ".")          # 5000000 -> Rp5.000.000


def nama_periode(bulan, tahun):
    return NAMA_BULAN[bulan - 1] + " " + str(tahun)       # Januari 2026


def kunci_id_karyawan(data):
    return data.id_karyawan


def kunci_periode(data):
    return (data.tahun, data.bulan, data.id_karyawan)


def saring_data(daftar_data, id_karyawan=None, bulan=None, tahun=None):
    """Mengambil data yang cocok dengan isian yang diberikan (yang None diabaikan), urut berdasarkan periode.
    Berlaku untuk daftar Absensi maupun Penggajian karena keduanya punya id_karyawan, bulan, dan tahun."""
    hasil = []
    for data in daftar_data:
        if id_karyawan is not None and data.id_karyawan != id_karyawan:
            continue
        if bulan is not None and data.bulan != bulan:
            continue
        if tahun is not None and data.tahun != tahun:
            continue
        hasil.append(data)
    return sorted(hasil, key=kunci_periode)


def cetak_baris(isi_baris, lebar_kolom, pemisah=" | "):
    bagian_baris = []
    for nomor in range(len(isi_baris)):
        bagian_baris.append(str(isi_baris[nomor]).ljust(lebar_kolom[nomor]))
    print(pemisah.join(bagian_baris))


def cetak_tabel(judul_kolom, daftar_baris):
    lebar_kolom = []                    # lebar kolom = tulisan terpanjang di kolom itu
    for nomor in range(len(judul_kolom)):
        lebar = len(str(judul_kolom[nomor]))
        for baris in daftar_baris:
            lebar = max(lebar, len(str(baris[nomor])))
        lebar_kolom.append(lebar)
    cetak_baris(judul_kolom, lebar_kolom)
    cetak_baris(["-" * lebar for lebar in lebar_kolom], lebar_kolom, pemisah="-+-")
    for baris in daftar_baris:
        cetak_baris(baris, lebar_kolom)


def buat_baris_gaji(gaji, nama_karyawan):
    """Satu baris tabel penggajian (kolom sesuai JUDUL_KOLOM_GAJI)."""
    return [gaji.id_karyawan, nama_karyawan, rupiah(gaji.gaji_pokok), rupiah(gaji.tunjangan),
            gaji.jumlah_alpha, rupiah(gaji.total_potongan), rupiah(gaji.gaji_bersih)]


def cetak_tabel_absensi(daftar_absensi):
    baris_tabel = []
    for absensi in daftar_absensi:
        baris_tabel.append([absensi.id_karyawan, nama_periode(absensi.bulan, absensi.tahun),
                            absensi.hadir, absensi.izin, absensi.sakit, absensi.alpha])
    cetak_tabel(["ID Karyawan", "Periode", "Hadir", "Izin", "Sakit", "Alpha"], baris_tabel)


def cetak_tabel_riwayat_gaji(daftar_gaji):
    baris_tabel = []
    for gaji in daftar_gaji:
        baris_tabel.append([nama_periode(gaji.bulan, gaji.tahun), rupiah(gaji.gaji_pokok), rupiah(gaji.tunjangan),
                            gaji.jumlah_alpha, rupiah(gaji.total_potongan), rupiah(gaji.gaji_bersih)])
    cetak_tabel(["Periode", "Gaji Pokok", "Tunjangan", "Alpha", "Potongan", "Gaji Bersih"], baris_tabel)

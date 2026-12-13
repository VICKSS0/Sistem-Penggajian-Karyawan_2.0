

# LAPORAN PROYEK AKHIR PEMROGRAMAN BERBASIS OBJEK
## Sistem Penggajian Karyawan (SIPEGA) Menggunakan Python

**Sampul (lengkapi):** Mata kuliah: [isi] | Kelas: [isi] | Kelompok: [isi]
Anggota 1: [nama/NIM] | Anggota 2: [nama/NIM] | Anggota 3: [nama/NIM]
Program Studi Informatika, Fakultas Sains dan Teknologi, Universitas Jambi

---

## BAB I - PENDAHULUAN

### 1.1 Latar Belakang
Perusahaan yang menghitung gaji secara manual rentan terhadap salah hitung potongan, penggajian ganda, dan hilangnya riwayat gaji. Absensi bulanan yang tidak tercatat rapi juga membuat potongan sulit ditelusuri. SIPEGA dibuat sebagai aplikasi sederhana yang menghubungkan data karyawan, rekap absensi, dan perhitungan gaji sehingga hasilnya konsisten dan tersimpan permanen.

### 1.2 Tujuan dan Ruang Lingkup
**Tujuan:** (1) mengelola data karyawan tetap dan kontrak; (2) mencatat rekap absensi bulanan yang tervalidasi; (3) menghitung dan menyimpan gaji bulanan otomatis tanpa penggajian ganda; (4) menyediakan dua sudut pandang pengguna, yaitu admin dan karyawan, melalui satu layar login; (5) menerapkan empat pilar OOP dan pemisahan tanggung jawab sesuai SOLID.

**Fitur utama:** login dua peran (admin dan karyawan); admin: kelola karyawan, rekap absensi, proses penggajian bulanan, slip gaji, riwayat penggajian, empat laporan, dan reset password; karyawan: melihat data diri, rekap absensi, slip gaji, dan riwayat gaji miliknya sendiri.

**Batasan:** aplikasi terminal tanpa GUI; hanya dua peran (admin dan karyawan); absensi berupa rekap bulanan (bukan harian); nilai uang berupa bilangan bulat rupiah; laporan hanya ditampilkan di terminal.

---

## BAB II - ANALISIS DAN PERANCANGAN

### 2.1 Analisis Kebutuhan
**Proses bisnis utama (saling terkait):**
1. Kelola karyawan: data karyawan disimpan di `karyawan.json`.
2. Input rekap absensi bulanan: memerlukan karyawan terdaftar, disimpan di `absensi.json`.
3. Proses penggajian bulanan: membaca karyawan aktif dan rekap absensi, menghitung gaji, menyimpan ke `penggajian.json`.
4. Slip gaji, riwayat, dan laporan: membaca ketiga data di atas.
5. Login tunggal (username + password) untuk dua peran: username `admin` (akun bawaan) masuk sebagai admin; username lain adalah ID Karyawan dan masuk sebagai karyawan, dengan password yang dibuat sendiri saat login pertama (disimpan sebagai hash di `akun_karyawan.json`).

**Aturan bisnis:**
- ID Karyawan unik dan tidak boleh kosong; gaji pokok dan tunjangan tidak boleh negatif.
- Absensi: bulan 1-12, tahun 2000-2100, tidak negatif, total hari tidak nol dan tidak melebihi jumlah hari pada bulan tersebut.
- Gaji Bersih = Gaji Pokok + Tunjangan - Potongan Alpha; Potongan Alpha = Jumlah Alpha x Tarif per Hari. Izin dan sakit tidak dipotong.
- Tarif per hari alpha (asumsi): Karyawan Tetap Rp50.000; Karyawan Kontrak = gaji pokok dibagi 30.
- Gaji tidak diproses dua kali untuk ID Karyawan, bulan, dan tahun yang sama; hanya karyawan aktif yang digaji.
- Karyawan yang sudah punya riwayat gaji tidak dapat dihapus (cukup dinonaktifkan).
- Hak akses: admin mengelola seluruh data; karyawan hanya membaca data berdasarkan ID Karyawan miliknya sendiri dan tidak dapat memilih ID Karyawan lain.
- ID Karyawan `admin` tidak boleh dipakai karena sudah menjadi username admin.
- Password karyawan minimal 6 karakter, disimpan sebagai hash (PBKDF2 + salt), dan salah password 3 kali mengembalikan ke menu awal. Admin dapat mereset password; karyawan lalu membuat password baru saat login berikutnya. Akun ikut dihapus saat karyawan dihapus.

### 2.2 Class Diagram

```mermaid
classDiagram
    class Karyawan {
        <<abstract>>
        -id_karyawan
        -nama
        -jabatan
        -gaji_pokok
        -tunjangan
        -status_aktif
        +nama_jenis()*
        +hitung_tarif_potongan_alpha()*
        +hitung_gaji()
        +ubah_data()
        +tampilkan_data()
        +ke_dict()
    }
    class KaryawanTetap
    class KaryawanKontrak
    class Absensi {
        -id_karyawan
        -bulan
        -tahun
        -hadir
        -izin
        -sakit
        -alpha
        +tampilkan_data()
        +ke_dict()
    }
    class Penggajian {
        -id_karyawan
        -bulan
        -tahun
        -gaji_pokok
        -tunjangan
        -jumlah_alpha
        -tarif_potongan_alpha
        -total_potongan
        -gaji_bersih
        +hitung_potongan()
        +hitung_gaji_bersih()
        +tampilkan_slip_gaji()
        +ke_dict()
    }
    class AkunKaryawan {
        -id_karyawan
        -salt
        -hash_password
        +password_cocok()
        +ke_dict()
    }
    class PenyimpananJSON {
        +siapkan_file()
        +muat()
        +simpan()
    }
    class LayananKaryawan {
        +tambah()
        +ubah()
        +hapus()
        +cari_berdasarkan_id()
    }
    class LayananAbsensi {
        +cari()
        +simpan_rekap()
        +hapus_milik_karyawan()
    }
    class LayananPenggajian {
        +proses_bulanan()
        +cari()
        +punya_riwayat()
    }
    class LayananAkun {
        +password_benar()
        +buat_akun()
        +hapus_akun()
    }
    class Laporan {
        +data_karyawan()
        +rekap_absensi()
        +penggajian_bulanan()
        +total_pengeluaran_gaji()
    }
    class MenuLogin {
        +login()
        +password_benar()
        +buat_password_pertama()
    }
    class MenuAdmin
    class MenuKelolaKaryawan
    class MenuAbsensi
    class MenuPenggajian
    class MenuLaporan
    class MenuPortalKaryawan {
        +lihat_data_diri()
        +lihat_absensi()
        +lihat_slip_gaji()
        +lihat_riwayat_gaji()
    }
    class SistemPenggajian {
        +menu_utama()
    }
    Karyawan <|-- KaryawanTetap
    Karyawan <|-- KaryawanKontrak
    LayananKaryawan o-- Karyawan
    LayananAbsensi o-- Absensi
    LayananPenggajian o-- Penggajian
    LayananAkun o-- AkunKaryawan
    LayananKaryawan ..> PenyimpananJSON
    LayananAbsensi ..> PenyimpananJSON
    LayananPenggajian ..> PenyimpananJSON
    LayananAkun ..> PenyimpananJSON
    LayananPenggajian ..> LayananKaryawan
    LayananPenggajian ..> LayananAbsensi
    Laporan ..> LayananKaryawan
    Laporan ..> LayananAbsensi
    Laporan ..> LayananPenggajian
    MenuKelolaKaryawan ..> LayananKaryawan
    MenuKelolaKaryawan ..> LayananAkun
    MenuAbsensi ..> LayananAbsensi
    MenuPenggajian ..> LayananPenggajian
    MenuLaporan ..> Laporan
    MenuPortalKaryawan ..> LayananAbsensi
    MenuPortalKaryawan ..> LayananPenggajian
    MenuLogin ..> LayananAkun
    MenuLogin ..> LayananKaryawan
    MenuLogin o-- MenuAdmin
    MenuLogin o-- MenuPortalKaryawan
    MenuAdmin o-- MenuKelolaKaryawan
    MenuAdmin o-- MenuAbsensi
    MenuAdmin o-- MenuPenggajian
    MenuAdmin o-- MenuLaporan
    SistemPenggajian *-- MenuLogin
```

**Alasan pembagian tanggung jawab:**
- *Model* (`Karyawan`, `Absensi`, `Penggajian`) hanya memegang data beserta aturan validasinya.
- *PenyimpananJSON* satu-satunya yang menyentuh file JSON.
- *Layanan* memegang proses bisnis (tambah/ubah/hapus, rekap, penggajian) dan tidak berisi `print` atau `input`.
- *LayananAkun* mengurus pengecekan password admin dan karyawan (satu method `password_benar`); *AkunKaryawan* hanya menyimpan hash password.
- *Laporan dan Menu* mengurus tampilan dan input terminal. Sudut pandang admin ada di `MenuAdmin` (akses penuh), sedangkan sudut pandang karyawan ada di `MenuPortalKaryawan`, yang semua datanya diambil dari ID Karyawan karyawan yang sedang login sehingga tidak bisa melihat data orang lain.
- *SistemPenggajian* hanya merakit semua bagian dan menjalankan layar login.

### 2.3 Struktur Data dan Penyimpanan File
Empat file JSON di folder `data/`, dibuat otomatis (awalnya `[]`):

| File | Isi per data | Keterkaitan |
|---|---|---|
| `karyawan.json` | id_karyawan, nama, jabatan, gaji_pokok, tunjangan, status (Tetap/Kontrak), status_aktif | ID Karyawan menjadi kunci |
| `absensi.json` | id_karyawan, bulan, tahun, hadir, izin, sakit, alpha | `id_karyawan` merujuk karyawan; unik per id_karyawan + bulan + tahun |
| `akun_karyawan.json` | id_karyawan, salt, hash_password (password tidak disimpan dalam teks asli) | `id_karyawan` merujuk karyawan; dibuat saat login pertama; dihapus saat karyawan dihapus atau direset admin |
| `penggajian.json` | id_karyawan, bulan, tahun, gaji_pokok, tunjangan, jumlah_alpha, tarif_potongan_alpha, total_potongan, gaji_bersih | `id_karyawan` merujuk karyawan; berasal dari karyawan + absensi periode yang sama; unik per id_karyawan + bulan + tahun |

Contoh struktur satu data penggajian (ilustrasi bentuk, bukan data bawaan program):
```json
{"id_karyawan": "K001", "bulan": 1, "tahun": 2026, "gaji_pokok": 5000000, "tunjangan": 500000,
 "jumlah_alpha": 3, "tarif_potongan_alpha": 50000, "total_potongan": 150000, "gaji_bersih": 5350000}
```

---

## BAB III - IMPLEMENTASI DAN PENGUJIAN

### 3.1 Struktur Proyek
Folder disusun menurut tanggung jawab: `model/` (data), `layanan/` (proses bisnis dan penyimpanan), `tampilan/` (terminal), ditambah `sistem.py`, `pengaturan.py`, `alat_umum.py`, dan `main.py`. Dua sudut pandang dipisahkan menjadi `MenuAdmin` dan `MenuPortalKaryawan`, yang keduanya memakai layanan yang sama (daftar lengkap ada di README).

**Penerapan SOLID:**
- **S (Single Responsibility):** setiap class punya satu tugas, misalnya `PenyimpananJSON` hanya baca/tulis file, `LayananAkun` hanya urusan login, `LayananPenggajian` hanya proses gaji, `Laporan` hanya menampilkan laporan.
- **O (Open/Closed), sebagian:** jenis karyawan baru ditambahkan dengan membuat class turunan `Karyawan`; logika penggajian tidak perlu diubah. Namun fungsi `buat_karyawan()` masih perlu satu tambahan baris.
- **L (Liskov):** `KaryawanTetap` dan `KaryawanKontrak` dapat dipakai di mana pun `Karyawan` dipakai (misalnya di `proses_bulanan`) tanpa mengubah perilaku yang diharapkan.
- **I (Interface Segregation), terbatas:** class kecil dengan method seperlunya; tidak ada class yang dipaksa memiliki method yang tidak dipakai.
- **D (Dependency Inversion), bentuk sederhana:** layanan menerima objek penyimpanan lewat constructor (bukan membuatnya sendiri), dan menu menerima layanan lewat constructor. Aplikasi tidak memakai interface formal.

### 3.2 Implementasi OOP

**Encapsulation** (`model/karyawan.py`, class `Karyawan`): atribut private dengan property; setter memvalidasi; ID Karyawan tanpa setter.
```python
@property
def gaji_pokok(self):
    return self.__gaji_pokok

@gaji_pokok.setter
def gaji_pokok(self, nilai):
    self.__gaji_pokok = periksa_uang(nilai, "Gaji pokok")   # menolak negatif
```
`Absensi` dan `Penggajian` (`model/absensi.py`, `model/penggajian.py`) juga private dan hanya-baca, sehingga rekap yang valid dan riwayat gaji tidak bisa diubah dari luar. `AkunKaryawan` (`model/akun.py`) menyembunyikan salt dan hash password; dari luar hanya bisa memanggil `password_cocok()`.

**Inheritance** (`model/karyawan.py`): `KaryawanTetap` dan `KaryawanKontrak` mewarisi atribut dan method `Karyawan` (`hitung_gaji`, `ubah_data`, `tampilkan_data`, `ke_dict`).

**Abstraction** (`model/karyawan.py`): `Karyawan` adalah abstract class; `nama_jenis()` dan `hitung_tarif_potongan_alpha()` wajib diisi class turunan.
```python
@abstractmethod
def hitung_tarif_potongan_alpha(self):
    """Potongan gaji untuk 1 hari alpha (aturannya berbeda tiap jenis karyawan)."""
```

**Polymorphism** (`layanan/layanan_penggajian.py`, method `proses_bulanan`): method yang sama dipanggil untuk semua karyawan, hasilnya mengikuti jenisnya.
```python
tarif_alpha = karyawan.hitung_tarif_potongan_alpha()   # Tetap: 50.000 | Kontrak: gaji pokok // 30
```
Implementasi turunan: `KaryawanTetap.hitung_tarif_potongan_alpha()` mengembalikan tarif tetap; `KaryawanKontrak.hitung_tarif_potongan_alpha()` mengembalikan `gaji_pokok // 30`.

### 3.3 Implementasi Penyimpanan File
Contoh alur **Proses Penggajian Bulanan** (`LayananPenggajian.proses_bulanan`):
1. Membaca karyawan aktif dari `LayananKaryawan` (data dimuat dari `karyawan.json` saat program dibuka).
2. Untuk tiap karyawan, memeriksa `penggajian.json` (sudah digaji?) dan mengambil rekap dari `absensi.json` (jika belum ada, dilewati).
3. Membuat objek `Penggajian` (tarif sesuai jenis karyawan), menghitung potongan dan gaji bersih.
4. Menyimpan seluruh hasil ke `penggajian.json` lewat `PenyimpananJSON.simpan()` (ditulis ke file sementara lalu `os.replace` agar file lama aman).

Saat program dibuka kembali, `PenyimpananJSON.muat()` membaca ulang ketiga file sehingga data tetap tersedia.

### 3.4 Hasil Program
Berikut hasil nyata dari eksekusi program (input: K001 Tetap gaji pokok 5.000.000 tunjangan 500.000 alpha 3; K002 Kontrak gaji pokok 3.000.000 tunjangan 200.000 alpha 2; periode Januari 2026):

```
Berhasil diproses untuk Januari 2026:
ID Karyawan  | Nama         | Gaji Pokok  | Tunjangan | Alpha | Potongan  | Gaji Bersih
-----+--------------+-------------+-----------+-------+-----------+------------
K001 | Budi Santoso | Rp5.000.000 | Rp500.000 | 3     | Rp150.000 | Rp5.350.000
K002 | Rina Kontrak | Rp3.000.000 | Rp200.000 | 2     | Rp200.000 | Rp3.000.000
```
```
Jumlah Alpha    : 3 hari
Tarif per Alpha : Rp50.000
Potongan Alpha  : Rp150.000 (3 x Rp50.000)
GAJI BERSIH     : Rp5.350.000
  = Rp5.000.000 + Rp500.000 - Rp150.000
```
[Tambahkan screenshot dari VS Code milik sendiri sebagai bukti tambahan.]

### 3.5 Pengujian Fungsional
Pengujian dijalankan otomatis dengan skrip Python yang menjalankan `main.py` pada folder kosong (73 pemeriksaan: 73 lulus, 0 gagal). Ringkasan skenario utama:

| Skenario | Hasil yang diharapkan | Hasil aktual | Status |
|---|---|---|---|
| Menyimpan karyawan valid (2 Tetap, 1 Kontrak) | 3 data tersimpan di `karyawan.json` dengan jenis benar | Sesuai | Berhasil |
| Input absensi lalu proses gaji karyawan Tetap (alpha 3) | Potongan Rp150.000, gaji bersih Rp5.350.000 | Sesuai | Berhasil |
| Proses gaji karyawan Kontrak (gaji pokok 3.000.000, tunjangan 200.000, alpha 2) | Tarif Rp100.000, potongan Rp200.000, gaji bersih Rp3.000.000 | Sesuai | Berhasil |
| Membuka aplikasi kembali | Data karyawan, absensi, dan penggajian masih tersedia, file tidak berubah | Sesuai | Berhasil |
| Penggajian periode yang sama diproses lagi | Ditolak untuk semua karyawan, data tidak bertambah | Sesuai | Berhasil |
| Login dengan username `admin` benar / salah 3 kali | Langsung masuk menu admin (tanpa memilih peran) / kembali ke layar awal | Sesuai | Berhasil |
| Login pertama dengan ID Karyawan (buat password), lalu lihat data diri, absensi, slip, dan riwayat sendiri | Password tersimpan sebagai hash; hanya data milik sendiri yang tampil | Sesuai | Berhasil |
| Admin mereset password lalu karyawan login kembali | Karyawan diminta membuat password baru | Sesuai | Berhasil |

Kondisi tidak valid yang juga diuji (program tidak berhenti): password pendek atau tidak sama, username tidak terdaftar saat login, memakai ID Karyawan `admin`, ID Karyawan/nama kosong, ID Karyawan duplikat, gaji negatif atau berupa huruf, bulan 13, total absensi melebihi hari dalam bulan, menghapus karyawan yang punya riwayat gaji, serta file JSON rusak/hilang/tidak lengkap.

Keterbatasan pengujian: belum diuji manual langsung di VS Code/Windows oleh penulis.

---

## BAB IV - PENUTUP

### 4.1 Kesimpulan
SIPEGA berhasil mengelola data karyawan, rekap absensi bulanan, penggajian otomatis, slip gaji, riwayat, dan laporan dengan penyimpanan JSON permanen. Aplikasi mendukung dua sudut pandang (admin dan karyawan) dengan login terpisah. Empat pilar OOP diterapkan dan dapat ditunjukkan pada kode; tanggung jawab dipisahkan ke lapisan model, layanan, dan tampilan. Semua fitur utama telah diuji dengan hasil sesuai harapan.

### 4.2 Kendala dan Keterbatasan
1. Perbedaan aturan karyawan Tetap dan Kontrak (tarif potongan alpha) merupakan asumsi dan perlu disesuaikan dengan kebijakan sebenarnya.
2. Aplikasi hanya berbasis terminal, tanpa ekspor laporan ke PDF/Excel. Akun admin bersifat bawaan (username dan password tertulis di `pengaturan.py`), sehingga belum cocok untuk penggunaan nyata.
3. Karena karyawan membuat password sendiri saat login pertama, siapa pun yang mengetahui ID Karyawan yang belum pernah login dapat membuat password lebih dulu. Mitigasinya: admin dapat mereset password.
4. Penerapan Open/Closed dan Dependency Inversion masih berbentuk sederhana (tanpa interface formal).
5. Jika satu file JSON rusak, seluruh isi file itu dicadangkan dan aplikasi memulai dengan data kosong untuk file tersebut (data asli aman di file cadangan).

---

## LAMPIRAN
- Tautan repository GitHub: [isi link repositori]

| Anggota (nama/NIM) | Class/file yang dibuat | Kontribusi utama |
|---|---|---|
| Anggota 1: [isi] | [isi] | [isi] |
| Anggota 2: [isi] | [isi] | [isi] |
| Anggota 3: [isi] | [isi] | [isi] |

## ASUMSI YANG DIGUNAKAN
1. Tarif potongan alpha: Karyawan Tetap Rp50.000/hari; Karyawan Kontrak gaji pokok dibagi 30 (usulan untuk memberi perbedaan perilaku yang nyata; dapat diubah di `pengaturan.py`).
2. Nilai uang berupa bilangan bulat rupiah; tahun valid 2000-2100.
3. Satu rekap absensi per karyawan per bulan; dapat diganti selama belum dipakai penggajian.
4. Hanya karyawan aktif yang digaji; gaji bersih negatif dilewati dengan pesan.
5. Karyawan berriwayat gaji tidak dapat dihapus; jenis karyawan boleh diubah lewat menu Ubah Data.
6. Layar awal hanya berisi Login dan Keluar; peran ditentukan dari username. Akun admin bawaan: username `admin`, password `admin123` (dapat diubah di `pengaturan.py`); karyawan nonaktif tetap dapat login untuk melihat slip dan riwayatnya; karyawan hanya dapat melihat data (tidak mengubah data atau password sendiri).
7. Folder `data/` sengaja tidak disertakan (program membuatnya sendiri dan data dimasukkan lewat aplikasi).

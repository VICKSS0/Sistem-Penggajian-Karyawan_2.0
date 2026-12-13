# SIPEGA - Sistem Penggajian Karyawan

Aplikasi terminal (CLI) berbasis Python dengan konsep OOP. Data disimpan permanen dalam file JSON.
Memiliki **dua sudut pandang**: **Admin** (mengelola semua data) dan **Karyawan/User** (hanya melihat data miliknya sendiri).

## Struktur Folder

```
SistemPenggajian/
├── main.py                          <- titik awal program (jalankan file ini)
├── sistem.py                        <- class SistemPenggajian: merakit semua bagian
├── pengaturan.py                    <- lokasi data, akun admin, tarif potongan alpha, aturan login
├── alat_umum.py                     <- format rupiah/periode, cetak tabel, kunci pengurutan
├── model/                           <- data dan aturan data
│   ├── karyawan.py                  <- Karyawan (abstract), KaryawanTetap, KaryawanKontrak
│   ├── absensi.py                   <- Absensi
│   ├── penggajian.py                <- Penggajian
│   └── akun.py                      <- AkunKaryawan (password di-hash)
├── layanan/                         <- proses bisnis dan penyimpanan
│   ├── penyimpanan_json.py          <- PenyimpananJSON (baca/tulis JSON)
│   ├── layanan_karyawan.py          <- LayananKaryawan
│   ├── layanan_absensi.py           <- LayananAbsensi
│   ├── layanan_penggajian.py        <- LayananPenggajian
│   └── layanan_akun.py              <- LayananAkun (login admin dan karyawan)
├── tampilan/                        <- tampilan terminal
│   ├── alat_terminal.py             <- fungsi bertanya (dengan validasi), password, jalankan_menu
│   ├── menu_login.py                <- MenuLogin (layar awal: Login / Keluar)
│   ├── menu_admin.py                <- MenuAdmin (sudut pandang admin)
│   ├── menu_kelola_karyawan.py      <- MenuKelolaKaryawan
│   ├── menu_absensi.py              <- MenuAbsensi
│   ├── menu_penggajian.py           <- MenuPenggajian
│   ├── menu_laporan.py              <- MenuLaporan
│   ├── menu_portal_karyawan.py      <- MenuPortalKaryawan (sudut pandang karyawan)
│   └── laporan.py                   <- Laporan
├── README.md
└── data/                            <- DIBUAT OTOMATIS saat program pertama kali dijalankan
    ├── karyawan.json
    ├── absensi.json
    ├── penggajian.json
    └── akun_karyawan.json
```

Folder `data/` dan keempat file JSON tidak perlu dibuat manual. Awalnya kosong (`[]`); semua data dimasukkan lewat aplikasi.

## Cara Menjalankan di VS Code

1. Pastikan Python 3.7 atau lebih baru terpasang (`python --version`).
2. Buka folder `SistemPenggajian` di VS Code (File > Open Folder).
3. Buka terminal (Terminal > New Terminal), lalu jalankan:
   ```
   python main.py
   ```
   (Di macOS/Linux, jika gagal coba `python3 main.py`.)
4. Pasang library warna terminal satu kali: `pip install -r requirements.txt` (hanya `colorama`).

## Login

Layar awal hanya punya dua pilihan: **Login** dan **Keluar**. Pada Login, langsung masukkan username dan password; program menentukan sendiri apakah Anda admin atau karyawan.

| Username | Password | Masuk sebagai |
|---|---|---|
| `admin` | `admin123` (akun bawaan, ASUMSI; dapat diubah di `pengaturan.py`) | Admin |
| ID Karyawan (misalnya `K001`) | Dibuat sendiri oleh karyawan saat login pertama | Karyawan |

- Pada login pertama, setelah mengetik ID Karyawan, program meminta karyawan membuat password (minimal 6 karakter, diketik dua kali). Login berikutnya memakai ID Karyawan + password tersebut.
- ID Karyawan `admin` tidak dapat dipakai karena sudah menjadi username admin.
- Salah password 3 kali mengembalikan ke layar awal.
- Password karyawan disimpan dalam bentuk hash (bukan teks asli) di `akun_karyawan.json`. Ketikan password tidak tampil di layar.
- Karyawan lupa password: admin memakai menu **Kelola Data Karyawan > Reset Password Karyawan**, lalu karyawan membuat password baru saat login berikutnya.

## Menu Admin
Kelola Data Karyawan (tambah, tampilkan, cari, ubah, hapus, reset password), Rekap Absensi, Penggajian (proses bulanan, slip gaji, riwayat), Laporan (data karyawan, rekap absensi, penggajian bulanan, total pengeluaran gaji).

## Menu Karyawan (hanya data milik sendiri)
Data Diri Saya, Rekap Absensi Saya, Slip Gaji Saya, Riwayat Gaji Saya.

## Alur Pemakaian

1. Admin: tambah karyawan, input rekap absensi, lalu proses penggajian bulanan.
2. Karyawan: login dengan ID Karyawan, buat password, lalu lihat slip gaji dan riwayatnya.

Tips: ketik `batal` pada isian apa pun untuk kembali ke menu. Pada Ubah Data, tekan Enter untuk tidak mengubah suatu isian.

## Aturan Perhitungan

- Gaji Bersih = Gaji Pokok + Tunjangan - Potongan Alpha
- Potongan Alpha = Jumlah Alpha x Tarif Potongan per Hari
- Izin dan sakit tidak dipotong.
- **Tarif potongan per hari alpha (ASUMSI, dapat diubah di `pengaturan.py`):**
  - Karyawan Tetap: Rp50.000 per hari.
  - Karyawan Kontrak: gaji pokok dibagi 30 hari.
- Tarif disimpan bersama setiap data gaji, sehingga riwayat lama tidak berubah jika aturan diganti.
- Penggajian tidak bisa ganda untuk ID Karyawan + bulan + tahun yang sama.
- Hanya karyawan aktif yang digaji. Jika gaji bersih negatif, karyawan itu dilewati dengan pesan.
- Karyawan yang sudah punya riwayat penggajian tidak bisa dihapus; ubah keaktifannya menjadi Nonaktif. Jika karyawan dihapus, akun passwordnya ikut terhapus.
- Karyawan nonaktif tetap bisa login untuk melihat slip dan riwayat gajinya (ASUMSI).
- Jika file JSON rusak, program membuat salinan `*.rusak-<waktu>` lebih dulu sehingga data lama tidak hilang.

## Peta Modul (bagian mana mengerjakan apa)

| Ingin mengubah / membaca... | Buka file |
|---|---|
| Aturan data karyawan, inheritance, polymorphism, abstraction | `model/karyawan.py` |
| Aturan validasi absensi | `model/absensi.py` |
| Rumus potongan, gaji bersih, tampilan slip | `model/penggajian.py` |
| Hash password karyawan | `model/akun.py` |
| Akun admin, tarif potongan alpha, jumlah percobaan login | `pengaturan.py` |
| Aturan login admin dan karyawan | `layanan/layanan_akun.py` |
| Alur proses penggajian bulanan | `layanan/layanan_penggajian.py` |
| Cara data dibaca/ditulis ke JSON | `layanan/penyimpanan_json.py` |
| Layar login dan pembuatan password pertama | `tampilan/menu_login.py` |
| Menu admin | `tampilan/menu_admin.py`, `menu_kelola_karyawan.py`, `menu_absensi.py`, `menu_penggajian.py`, `menu_laporan.py` |
| Menu karyawan | `tampilan/menu_portal_karyawan.py` |
| Isi laporan | `tampilan/laporan.py` |

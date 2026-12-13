"""Class PenyimpananJSON: satu-satunya bagian program yang membaca dan menulis file JSON."""
import json
import os
import shutil
from datetime import datetime

from colorama import Fore, init

init(autoreset=True)


class PenyimpananJSON:
    def __init__(self, folder_data):
        self.folder_data = folder_data

    def lokasi_file(self, nama_file):
        return os.path.join(self.folder_data, nama_file)

    def siapkan_file(self, nama_file):
        """Membuat folder dan file kosong jika belum ada. File yang sudah ada tidak disentuh."""
        os.makedirs(self.folder_data, exist_ok=True)
        if not os.path.exists(self.lokasi_file(nama_file)):
            self.simpan(nama_file, [])

    def muat(self, nama_file, fungsi_pembuat_objek):
        """Membaca file JSON menjadi daftar objek. Jika file rusak/tidak lengkap, file asli dicadangkan dulu."""
        lokasi = self.lokasi_file(nama_file)
        if not os.path.exists(lokasi):
            return []
        try:
            with open(lokasi, "r", encoding="utf-8") as file_json:
                isi_file = json.load(file_json)
            daftar_objek = []
            for data in isi_file:
                daftar_objek.append(fungsi_pembuat_objek(data))
            return daftar_objek
        except (ValueError, KeyError, TypeError):      # ValueError juga mencakup format JSON yang rusak
            lokasi_cadangan = f"{lokasi}.rusak-{datetime.now():%Y%m%d-%H%M%S}"
            shutil.copy2(lokasi, lokasi_cadangan)
            print(f"{Fore.RED}Peringatan: {nama_file} rusak atau berisi data tidak lengkap/tidak valid. "
                  f"Salinan asli: {os.path.basename(lokasi_cadangan)}. Program mulai dengan data kosong.")
        except OSError as pesan_error:
            print(f"{Fore.RED}Peringatan: {nama_file} tidak dapat dibuka ({pesan_error}).")
        return []

    def simpan(self, nama_file, daftar_objek):
        """Menulis ke file sementara dulu lalu menggantikan file lama, agar file lama tidak rusak di tengah jalan."""
        lokasi = self.lokasi_file(nama_file)
        daftar_dict = []
        for objek in daftar_objek:
            daftar_dict.append(objek.ke_dict())
        try:
            os.makedirs(self.folder_data, exist_ok=True)
            with open(lokasi + ".tmp", "w", encoding="utf-8") as file_json:
                json.dump(daftar_dict, file_json, indent=2, ensure_ascii=False)
            os.replace(lokasi + ".tmp", lokasi)
        except OSError as pesan_error:
            print(f"{Fore.RED}GAGAL menyimpan {nama_file}: {pesan_error}")

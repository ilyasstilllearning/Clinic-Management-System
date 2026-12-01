# Menu untuk admin. Semua fitur ada di kelola.py.
from InquirerPy import inquirer
from InquirerPy.base.control import Choice

from kelola import (kelola_pasien, lihat_dokter, buat_pemeriksaan,
                    lihat_pemeriksaan, bayar_pemeriksaan, laporan_klinik)
from tampilan import baris, bersihkan


def menu_admin():
    bersihkan()
    while True:
        print(baris)
        print("Menu Admin")

        pilihan = inquirer.select(
            message="Pilihan yang tersedia: ",
            choices=[
                Choice(value=1, name="[1].Kelola pasien"),
                Choice(value=2, name="[2].Lihat dokter & jadwal"),
                Choice(value=3, name="[3].Buat pemeriksaan"),
                Choice(value=4, name="[4].Daftar pemeriksaan"),
                Choice(value=5, name="[5].Pembayaran"),
                Choice(value=6, name="[6].Laporan klinik"),
                Choice(value=7, name="[7].Logout"),
            ]
        ).execute()

        if pilihan == 1:
            kelola_pasien()
        elif pilihan == 2:
            lihat_dokter()
        elif pilihan == 3:
            buat_pemeriksaan()
        elif pilihan == 4:
            lihat_pemeriksaan()
        elif pilihan == 5:
            bayar_pemeriksaan()
        elif pilihan == 6:
            laporan_klinik()
        elif pilihan == 7:
            break

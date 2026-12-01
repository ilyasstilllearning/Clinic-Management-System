from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
from kelola_pasien import tampilan_kelola_pasien
from kelola_dokter import tampilkan_dokter
from kelola_pemeriksaan import buat_pemeriksaan, tampilkan_pemeriksaan
from kelola_pembayaran import bayar_pemeriksaan
from rekapitulasi import rekapitulasi
from util import baris, reset, pilih


def menu_admin():
    while True:
        reset()
        print(baris)
        print("C L I N I C   M A N A G E".center(60))
        print("Sistem Manajemen Klinik".center(60))
        print(baris)
        print("SELAMAT DATANG DI MENU ADMIN".center(60))
        print(baris)
        pilihan = pilih("PILIHAN YANG TERSEDIA: ", [
            Choice(value=1, name="[1] Kelola Data Pasien"),
            Choice(value=2, name="[2] Lihat Dokter & Jadwal"),
            Choice(value=3, name="[3] Buat Pemeriksaan"),
            Choice(value=4, name="[4] Daftar Pemeriksaan"),
            Choice(value=5, name="[5] Pembayaran"),
            Choice(value=6, name="[6] Rekapitulasi"),
            Choice(value=7, name="[7] Logout"),
            Separator(baris),
        ])

        if pilihan == 1:
            tampilan_kelola_pasien()
        elif pilihan == 2:
            tampilkan_dokter()
        elif pilihan == 3:
            buat_pemeriksaan()
        elif pilihan == 4:
            tampilkan_pemeriksaan()
        elif pilihan == 5:
            bayar_pemeriksaan()
        elif pilihan == 6:
            rekapitulasi()
        else:  # 7 atau Ctrl+C
            break

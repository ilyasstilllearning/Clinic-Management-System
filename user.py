from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
from data import data_pasien
from kelola_dokter import tampilkan_dokter
import fitur_user as user
from util import baris, reset, pilih


def menu_user(kode_pasien):
    nama = data_pasien[kode_pasien]["nama"]
    while True:
        reset()
        print(baris)
        print("ClinicManage - Pendaftaran Pasien".center(60))
        print(baris)
        print(f"Selamat datang, {nama}".center(60))
        print(baris)
        pilihan = pilih("PILIHAN MENU: ", [
            Choice(value=1, name="- Lihat Dokter & Jadwal"),
            Choice(value=2, name="- Daftar Periksa"),
            Choice(value=3, name="- Riwayat & Pembayaran"),
            Choice(value=4, name="- Logout"),
            Separator(baris),
        ])

        if pilihan == 1:
            tampilkan_dokter()
        elif pilihan == 2:
            user.daftar_periksa(kode_pasien)
        elif pilihan == 3:
            user.riwayat_pembayaran(kode_pasien)
        else:  # 4 atau Ctrl+C
            return

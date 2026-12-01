# Menu untuk admin. Semua fiturnya ada di kelola.py.
from kelola import (kelola_pasien, lihat_dokter, buat_pemeriksaan,
                    lihat_pemeriksaan, bayar_pemeriksaan, laporan_klinik)
from validasi import tampilkan_menu
from tampilan import bersihkan


def menu_admin():
    bersihkan()
    while True:
        pilihan = tampilkan_menu("Menu Admin", (
            "Kelola pasien", "Lihat dokter & jadwal", "Buat pemeriksaan",
            "Daftar pemeriksaan", "Pembayaran", "Laporan klinik", "Logout"))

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

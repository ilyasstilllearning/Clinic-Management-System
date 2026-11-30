
from tampilan import bersihkan, jeda, judul, pilih_menu
from pasien import kelola_pasien
from dokter import lihat_dokter
from pemeriksaan import buat_pemeriksaan_admin, lihat_pemeriksaan, bayar_pemeriksaan
from laporan import laporan_klinik


def menu_admin():
    while True:
        bersihkan()
        judul("MENU ADMIN")
        pilihan = pilih_menu("Pilih menu:", [
            (1, "[1].Kelola pasien"), (2, "[2].Lihat dokter & jadwal"),
            (3, "[3].Buat pemeriksaan"), (4, "[4].Daftar pemeriksaan"),
            (5, "[5].Pembayaran"), (6, "[6].Laporan klinik"),
            None, (0, "[0].Logout"),
        ])
        if pilihan == 0:
            return
        if pilihan == 1:
            kelola_pasien()
            continue
        bersihkan()
        if pilihan == 2:
            lihat_dokter()
        elif pilihan == 3:
            buat_pemeriksaan_admin()
        elif pilihan == 4:
            lihat_pemeriksaan()
        elif pilihan == 5:
            bayar_pemeriksaan()
        elif pilihan == 6:
            laporan_klinik()
        jeda()
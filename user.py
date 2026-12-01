# Menu dan fitur untuk pasien (user).
from InquirerPy import inquirer
from InquirerPy.base.control import Choice

from data import db, simpan_data, tambah_pemeriksaan, hitung_tagihan
from validasi import input_kode, input_password, cek_pemeriksaan
from kelola import (tampil_dokter, tampil_tabel_pemeriksaan, lihat_dokter,
                    proses_pembayaran, tampil_rincian)
from tampilan import baris, judul, rp, bersihkan


def daftar_periksa(kode_pasien):
    bersihkan()
    judul("DAFTAR PERIKSA")
    pasien = db["pasien"][kode_pasien]

    tampil_dokter()
    print()
    kode_dokter = input_kode("Kode dokter: ", db["dokter"])
    if kode_dokter is None:
        return
    dokter = db["dokter"][kode_dokter]

    hari = inquirer.select(
        message="Pilih hari praktik: ",
        choices=dokter["hari"]
    ).execute()

    masalah = cek_pemeriksaan(db, kode_pasien, kode_dokter, hari)
    if masalah:
        for m in masalah:
            print(f"- {m}")
        return

    biaya, diskon, total = hitung_tagihan(pasien["umur"], dokter["tarif"])
    yakin = inquirer.confirm(
        message=f"Daftar ke {dokter['nama']} hari {hari} dengan total {rp(total)}?",
        default=True
    ).execute()
    if not yakin:
        print("Pendaftaran dibatalkan.")
        return

    pm = tambah_pemeriksaan(kode_pasien, kode_dokter, hari)
    print(f"\nPendaftaran berhasil! ID pemeriksaan kamu: {pm['id']}")
    tampil_rincian(pm)


def riwayat_pembayaran(kode_pasien):
    bersihkan()
    judul("RIWAYAT & PEMBAYARAN")

    riwayat = []
    belum = {}      # {"PM001": data pemeriksaan} khusus yang belum lunas
    for pm in db["pemeriksaan"]:
        if pm["kode_pasien"] == kode_pasien:
            riwayat.append(pm)
            if not pm["lunas"]:
                belum[pm["id"]] = pm

    if not riwayat:
        print("Kamu belum punya riwayat pemeriksaan.")
        return

    tampil_tabel_pemeriksaan(riwayat)

    if not belum:
        print("Semua tagihan kamu sudah lunas.")
        return

    mau_bayar = inquirer.confirm(message="Mau bayar tagihan sekarang?", default=False).execute()
    if not mau_bayar:
        return

    id_pm = input_kode("ID pemeriksaan yang dibayar: ", belum)
    if id_pm is None:
        return
    proses_pembayaran(belum[id_pm])


def ubah_password(kode_pasien):
    bersihkan()
    judul("UBAH PASSWORD")
    pasien = db["pasien"][kode_pasien]

    # Konfirmasi password lama (maksimal 3 kali)
    benar = False
    for percobaan in range(1, 4):
        lama = inquirer.secret(message="Password lama: ").execute()
        if lama == pasien["password"]:
            benar = True
            break
        sisa = 3 - percobaan
        if sisa > 0:
            print(f"Password lama salah! Sisa percobaan: {sisa}")
    if not benar:
        print("Password lama salah 3 kali.")
        return

    # Password baru
    while True:
        baru = input_password("Password baru: ", pasien["username"])
        if baru == lama:
            print("Password baru tidak boleh sama dengan yang lama!")
        elif baru != inquirer.secret(message="Ulangi password: ").execute():
            print("Password tidak sama, ulangi!")
        else:
            break

    pasien["password"] = baru
    simpan_data(db)
    print("Password berhasil diubah.")


def menu_user(kode_pasien):
    bersihkan()
    while True:
        print(baris)
        print("Menu User")

        pilihan = inquirer.select(
            message="Pilihan yang tersedia: ",
            choices=[
                Choice(value=1, name="[1].Lihat dokter & jadwal"),
                Choice(value=2, name="[2].Daftar periksa"),
                Choice(value=3, name="[3].Riwayat & pembayaran"),
                Choice(value=4, name="[4].Ubah password"),
                Choice(value=5, name="[5].Logout"),
            ]
        ).execute()

        if pilihan == 1:
            lihat_dokter()
        elif pilihan == 2:
            daftar_periksa(kode_pasien)
        elif pilihan == 3:
            riwayat_pembayaran(kode_pasien)
        elif pilihan == 4:
            ubah_password(kode_pasien)
        elif pilihan == 5:
            break

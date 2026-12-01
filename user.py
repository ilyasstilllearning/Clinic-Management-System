from InquirerPy import inquirer
from InquirerPy.base.control import Choice
import os

from data import db, simpan_data, buat_kode
from validasi import input_uang, input_kode
from kelola import rp, tampil_dokter, tampil_tabel_pemeriksaan, lihat_dokter

baris = "=" * 60


def daftarPeriksa(kodePasien):
    pasien = db["pasien"][kodePasien]

    tampil_dokter()
    kodeDokter = input_kode("\nKode dokter: ", db["dokter"])
    if kodeDokter is None:
        return
    dokter = db["dokter"][kodeDokter]

    hari = inquirer.select(
        message="Pilih hari praktik: ",
        choices=list(dokter["hari"])
    ).execute()

    # diskon 20% untuk umur 5 tahun ke bawah dan 60 tahun ke atas
    biaya = dokter["tarif"]
    if pasien["umur"] <= 5 or pasien["umur"] >= 60:
        diskon = biaya * 20 // 100
    else:
        diskon = 0
    total = biaya - diskon

    yakin = inquirer.confirm(
        message=f"Daftar ke {dokter['nama']} hari {hari} dengan total {rp(total)}?",
        default=True
    ).execute()
    if not yakin:
        print("Pendaftaran dibatalkan.")
        return

    idPm = buat_kode("PM", [pm["id"] for pm in db["pemeriksaan"]])
    db["pemeriksaan"].append({
        "id": idPm, "kode_pasien": kodePasien, "kode_dokter": kodeDokter,
        "hari": hari, "biaya": biaya, "diskon": diskon, "total": total,
        "lunas": False,
    })
    simpan_data(db)

    print(f"\nPendaftaran berhasil! ID pemeriksaan kamu: {idPm}")
    print(f"Biaya  : {rp(biaya)}")
    print(f"Diskon : {rp(diskon)}")
    print(f"Total  : {rp(total)}  (BELUM LUNAS)")


def riwayatPembayaran(kodePasien):
    os.system("cls")
    # hanya ambil pemeriksaan milik pasien yang sedang login
    riwayat = [pm for pm in db["pemeriksaan"] if pm["kode_pasien"] == kodePasien]
    if not riwayat:
        print("Kamu belum punya riwayat pemeriksaan.")
        return

    tampil_tabel_pemeriksaan(riwayat)

    belum = {pm["id"]: pm for pm in riwayat if not pm["lunas"]}
    if not belum:
        print("Semua tagihan kamu sudah lunas.")
        return

    mauBayar = inquirer.confirm(message="Mau bayar tagihan sekarang?", default=False).execute()
    if not mauBayar:
        return

    idPm = input_kode("ID pemeriksaan yang dibayar: ", belum)
    if idPm is None:
        return
    target = belum[idPm]

    print(f"Total tagihan: {rp(target['total'])}")
    bayar = input_uang("Uang bayar    : ")
    if bayar >= target["total"]:
        target["lunas"] = True
        simpan_data(db)
        print(f"Pembayaran berhasil! Kembalian: {rp(bayar - target['total'])}")
    else:
        print(f"Uang kurang {rp(target['total'] - bayar)}. Status tetap BELUM LUNAS.")


def menuUser(kodePasien):
    os.system("cls")
    while True:
        print(baris)
        print("Menu User")

        pilihan = inquirer.select(
            message="Pilihan yang tersedia: ",
            choices=[
                Choice(value=1, name="[1].Lihat dokter & jadwal"),
                Choice(value=2, name="[2].Daftar periksa"),
                Choice(value=3, name="[3].Riwayat & pembayaran"),
                Choice(value=4, name="[4].Logout"),
            ]
        ).execute()

        if pilihan == 1:
            lihat_dokter()
        elif pilihan == 2:
            daftarPeriksa(kodePasien)
        elif pilihan == 3:
            riwayatPembayaran(kodePasien)
        elif pilihan == 4:
            break
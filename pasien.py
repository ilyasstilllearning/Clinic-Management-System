
from InquirerPy import inquirer

from data import db, simpan_data
from validasi import input_angka, input_teks, input_kode
from tampilan import bersihkan, jeda, judul, pilih_menu
from auth import registrasi


def tampilkan_tabel_pasien(daftar):
    print(f"{'Kode':<6}{'Nama':<22}{'Umur':<6}{'Keluhan':<22}{'Username':<12}")
    print("-" * 68)
    for kode, p in daftar:
        print(f"{kode:<6}{p['nama']:<22}{p['umur']:<6}{p['keluhan']:<22}{p['username']:<12}")


def tambah_pasien():
    registrasi()


def tampil_pasien():
    judul("DATA PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return
    urutan = pilih_menu("Urutkan berdasarkan:", [
        (1, "Nama (A-Z)"), (2, "Umur (termuda)"), (3, "Umur (tertua)"), (4, "Kode"),
    ])
    daftar = list(db["pasien"].items())
    if urutan == 1:
        daftar = sorted(daftar, key=lambda x: x[1]["nama"].lower())
    elif urutan == 2:
        daftar = sorted(daftar, key=lambda x: x[1]["umur"])
    elif urutan == 3:
        daftar = sorted(daftar, key=lambda x: x[1]["umur"], reverse=True)
    else:
        daftar = sorted(daftar, key=lambda x: x[0])
    print()
    tampilkan_tabel_pasien(daftar)


def ubah_pasien():
    judul("UBAH DATA PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return
    tampilkan_tabel_pasien(db["pasien"].items())
    kode = input_kode("\nKode pasien yang diubah: ", db["pasien"])
    if kode is None:
        return
    bagian = pilih_menu("Bagian yang diubah:", [
        ("nama", "Nama"), ("umur", "Umur"), ("keluhan", "Keluhan"), (None, "Batal"),
    ])
    if bagian is None:
        return
    if bagian == "nama":
        db["pasien"][kode]["nama"] = input_teks("Nama baru    : ", mode="huruf")
    elif bagian == "umur":
        db["pasien"][kode]["umur"] = input_angka("Umur baru    : ", 0, 120)
    else:
        db["pasien"][kode]["keluhan"] = input_teks("Keluhan baru : ", maks=40)
    simpan_data(db)
    print("Data pasien berhasil diubah.")


def hapus_pasien():
    judul("HAPUS PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return
    tampilkan_tabel_pasien(db["pasien"].items())
    kode = input_kode("\nKode pasien yang dihapus: ", db["pasien"])
    if kode is None:
        return
    nama = db["pasien"][kode]["nama"]
    if inquirer.confirm(message=f"Hapus {nama} beserta riwayat pemeriksaannya?",
                        default=False).execute():
        del db["pasien"][kode]
        db["pemeriksaan"] = [pm for pm in db["pemeriksaan"] if pm["kode_pasien"] != kode]
        simpan_data(db)
        print("Data pasien dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def cari_pasien():
    judul("CARI PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return
    kunci = input_teks("Kata kunci (nama/kode): ", maks=30).lower()
    hasil = [(k, p) for k, p in db["pasien"].items()
             if kunci in p["nama"].lower() or kunci == k.lower()]
    print()
    if hasil:
        tampilkan_tabel_pasien(hasil)
    else:
        print("Data tidak ditemukan.")


def kelola_pasien():
    while True:
        bersihkan()
        judul("KELOLA PASIEN")
        pilihan = pilih_menu("Pilih menu:", [
            (1, "[1].Tambah pasien"), (2, "[2].Tampilkan pasien (bisa diurutkan)"),
            (3, "[3].Ubah data pasien"), (4, "[4].Hapus pasien"),
            (5, "[5].Cari pasien"), None, (0, "[0].Kembali"),
        ])
        if pilihan == 0:
            return
        bersihkan()
        if pilihan == 1:
            tambah_pasien()
        elif pilihan == 2:
            tampil_pasien()
        elif pilihan == 3:
            ubah_pasien()
        elif pilihan == 4:
            hapus_pasien()
        elif pilihan == 5:
            cari_pasien()
        jeda()
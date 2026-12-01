# Fitur-fitur yang dipakai admin (dan sebagian dipakai user):
# tabel, kelola pasien, pemeriksaan, pembayaran, laporan.
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from rich.markup import escape
from rich.table import Table

from data import db, simpan_data, tambah_pemeriksaan
from validasi import (input_angka, input_teks, input_uang, input_kode,
                      cek_pemeriksaan, punya_tagihan)
from auth import registrasi
from tampilan import baris, console, judul, rp, bersihkan


# ---------------------------------------------------------------
# Tabel (hanya menampilkan, tidak membersihkan layar)
# ---------------------------------------------------------------

def tampil_tabel_pasien(daftar):
    """daftar berisi pasangan (kode, data_pasien)."""
    tabel = Table()
    tabel.add_column("Kode")
    tabel.add_column("Nama")
    tabel.add_column("Umur", justify="right")
    tabel.add_column("Keluhan")
    tabel.add_column("Username")
    for kode, p in daftar:
        # escape() supaya tanda [ ] di keluhan tidak dianggap format warna
        tabel.add_row(kode, p["nama"], str(p["umur"]), escape(p["keluhan"]), p["username"])
    console.print(tabel)


def tampil_dokter():
    tabel = Table()
    tabel.add_column("Kode")
    tabel.add_column("Nama")
    tabel.add_column("Spesialis")
    tabel.add_column("Hari Praktik")
    tabel.add_column("Tarif", justify="right")
    for kode, d in db["dokter"].items():
        tabel.add_row(kode, d["nama"], d["spesialis"], ", ".join(d["hari"]), rp(d["tarif"]))
    console.print(tabel)


def tampil_tabel_pemeriksaan(daftar):
    tabel = Table()
    tabel.add_column("ID")
    tabel.add_column("Pasien")
    tabel.add_column("Dokter")
    tabel.add_column("Hari")
    tabel.add_column("Total", justify="right")
    tabel.add_column("Status")
    for pm in daftar:
        nama_pasien = db["pasien"][pm["kode_pasien"]]["nama"]
        nama_dokter = db["dokter"][pm["kode_dokter"]]["nama"]
        if pm["lunas"]:
            status = "[green]LUNAS[/green]"
        else:
            status = "[red]BELUM LUNAS[/red]"
        tabel.add_row(pm["id"], nama_pasien, nama_dokter, pm["hari"], rp(pm["total"]), status)
    console.print(tabel)


# ---------------------------------------------------------------
# Kelola pasien
# ---------------------------------------------------------------

def tampil_pasien():
    bersihkan()
    judul("DATA PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    urutan = inquirer.select(
        message="Urutkan berdasarkan: ",
        choices=[
            Choice(value=1, name="Nama (A-Z)"),
            Choice(value=2, name="Umur (termuda)"),
            Choice(value=3, name="Umur (tertua)"),
            Choice(value=4, name="Kode"),
        ]
    ).execute()

    daftar = list(db["pasien"].items())
    if urutan == 1:
        daftar.sort(key=lambda x: x[1]["nama"].lower())
    elif urutan == 2:
        daftar.sort(key=lambda x: x[1]["umur"])
    elif urutan == 3:
        daftar.sort(key=lambda x: x[1]["umur"], reverse=True)
    else:
        daftar.sort(key=lambda x: x[0])

    print()
    tampil_tabel_pasien(daftar)


def ubah_pasien():
    bersihkan()
    judul("UBAH DATA PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    tampil_tabel_pasien(db["pasien"].items())
    print()
    kode = input_kode("Kode pasien yang diubah: ", db["pasien"])
    if kode is None:
        return

    bagian = inquirer.select(
        message="Bagian yang diubah: ",
        choices=[
            Choice(value="nama", name="Nama"),
            Choice(value="umur", name="Umur"),
            Choice(value="keluhan", name="Keluhan"),
            Choice(value=None, name="Batal"),
        ]
    ).execute()

    if bagian == "nama":
        db["pasien"][kode]["nama"] = input_teks("Nama baru    : ", mode="huruf", minimal=3)
    elif bagian == "umur":
        db["pasien"][kode]["umur"] = input_angka("Umur baru    : ", 0, 120)
    elif bagian == "keluhan":
        db["pasien"][kode]["keluhan"] = input_teks("Keluhan baru : ", maks=40, minimal=3)
    else:
        return

    simpan_data(db)
    print("Data pasien berhasil diubah.")


def hapus_pasien():
    bersihkan()
    judul("HAPUS PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    tampil_tabel_pasien(db["pasien"].items())
    print()
    kode = input_kode("Kode pasien yang dihapus: ", db["pasien"])
    if kode is None:
        return
    if punya_tagihan(db, kode):
        print("Pasien masih punya tagihan belum lunas, tidak bisa dihapus!")
        return

    nama = db["pasien"][kode]["nama"]
    yakin = inquirer.confirm(
        message=f"Hapus {nama} beserta riwayat pemeriksaannya?",
        default=False
    ).execute()
    if not yakin:
        print("Penghapusan dibatalkan.")
        return

    del db["pasien"][kode]
    # Simpan hanya pemeriksaan milik pasien lain
    sisa = []
    for pm in db["pemeriksaan"]:
        if pm["kode_pasien"] != kode:
            sisa.append(pm)
    db["pemeriksaan"] = sisa
    simpan_data(db)
    print("Data pasien dihapus.")


def cari_pasien():
    bersihkan()
    judul("CARI PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    kunci = input_teks("Kata kunci (nama/kode): ", maks=30,
                       petunjuk="(sebagian nama, atau kode lengkap seperti P001)").lower()
    hasil = []
    for kode, p in db["pasien"].items():
        if kunci in p["nama"].lower() or kunci == kode.lower():
            hasil.append((kode, p))

    print()
    if hasil:
        tampil_tabel_pasien(hasil)
    else:
        print("Data tidak ditemukan.")


def kelola_pasien():
    bersihkan()
    while True:
        print(baris)
        print("Kelola Pasien")

        pilihan = inquirer.select(
            message="Pilihan yang tersedia: ",
            choices=[
                Choice(value=1, name="[1].Tambah pasien"),
                Choice(value=2, name="[2].Tampilkan pasien"),
                Choice(value=3, name="[3].Ubah data pasien"),
                Choice(value=4, name="[4].Hapus pasien"),
                Choice(value=5, name="[5].Cari pasien"),
                Choice(value=6, name="[6].Kembali"),
            ]
        ).execute()

        if pilihan == 1:
            registrasi()
        elif pilihan == 2:
            tampil_pasien()
        elif pilihan == 3:
            ubah_pasien()
        elif pilihan == 4:
            hapus_pasien()
        elif pilihan == 5:
            cari_pasien()
        elif pilihan == 6:
            break


# ---------------------------------------------------------------
# Dokter & pemeriksaan
# ---------------------------------------------------------------

def lihat_dokter():
    bersihkan()
    judul("DOKTER & JADWAL")
    tampil_dokter()


def tampil_rincian(pm):
    print(f"Biaya  : {rp(pm['biaya'])}")
    print(f"Diskon : {rp(pm['diskon'])}")
    print(f"Total  : {rp(pm['total'])}  (BELUM LUNAS)")


def buat_pemeriksaan():
    bersihkan()
    judul("BUAT PEMERIKSAAN")
    if not db["pasien"]:
        print("Tambah pasien terlebih dahulu!")
        return

    tampil_tabel_pasien(db["pasien"].items())
    print()
    kode_pasien = input_kode("Kode pasien: ", db["pasien"])
    if kode_pasien is None:
        return

    print()
    tampil_dokter()
    print()
    kode_dokter = input_kode("Kode dokter: ", db["dokter"])
    if kode_dokter is None:
        return

    hari = inquirer.select(
        message="Pilih hari praktik: ",
        choices=db["dokter"][kode_dokter]["hari"]
    ).execute()

    masalah = cek_pemeriksaan(db, kode_pasien, kode_dokter, hari)
    if masalah:
        for m in masalah:
            print(f"- {m}")
        return

    pm = tambah_pemeriksaan(kode_pasien, kode_dokter, hari)
    print(f"\nPemeriksaan {pm['id']} berhasil dibuat untuk {db['pasien'][kode_pasien]['nama']}.")
    tampil_rincian(pm)


def lihat_pemeriksaan():
    bersihkan()
    judul("DAFTAR PEMERIKSAAN")
    if not db["pemeriksaan"]:
        print("Belum ada data pemeriksaan.")
        return
    tampil_tabel_pemeriksaan(db["pemeriksaan"])


# ---------------------------------------------------------------
# Pembayaran & laporan
# ---------------------------------------------------------------

def proses_pembayaran(pm):
    """Minta uang bayar lalu tandai lunas. Dipakai admin dan user."""
    print(f"Total tagihan: {rp(pm['total'])}")
    bayar = input_uang("Uang bayar    : ")
    if bayar >= pm["total"]:
        pm["lunas"] = True
        simpan_data(db)
        print(f"Pembayaran berhasil! Kembalian: {rp(bayar - pm['total'])}")
    else:
        print(f"Uang kurang {rp(pm['total'] - bayar)}. Status tetap BELUM LUNAS.")


def bayar_pemeriksaan():
    bersihkan()
    judul("PEMBAYARAN")

    # belum = {"PM001": data pemeriksaan, ...} khusus yang belum lunas
    belum = {}
    for pm in db["pemeriksaan"]:
        if not pm["lunas"]:
            belum[pm["id"]] = pm
    if not belum:
        print("Tidak ada tagihan yang belum lunas.")
        return

    tampil_tabel_pemeriksaan(belum.values())
    print()
    id_pm = input_kode("ID pemeriksaan yang dibayar: ", belum, petunjuk="(contoh: PM001)")
    if id_pm is None:
        return
    proses_pembayaran(belum[id_pm])


def laporan_klinik():
    bersihkan()
    judul("LAPORAN KLINIK")

    jumlah_lunas = 0
    pendapatan = 0      # total dari yang sudah lunas
    tagihan = 0         # total dari yang belum lunas
    per_dokter = {}     # {"dr. Sari": jumlah pemeriksaan}
    for pm in db["pemeriksaan"]:
        if pm["lunas"]:
            jumlah_lunas += 1
            pendapatan += pm["total"]
        else:
            tagihan += pm["total"]
        nama_dokter = db["dokter"][pm["kode_dokter"]]["nama"]
        per_dokter[nama_dokter] = per_dokter.get(nama_dokter, 0) + 1

    jumlah_semua = len(db["pemeriksaan"])
    spesialis = set()
    for d in db["dokter"].values():
        spesialis.add(d["spesialis"])

    tabel = Table()
    tabel.add_column("Keterangan")
    tabel.add_column("Nilai", justify="right")
    tabel.add_row("Total pasien terdaftar", str(len(db["pasien"])))
    tabel.add_row("Total pemeriksaan", str(jumlah_semua))
    tabel.add_row("Lunas", str(jumlah_lunas))
    tabel.add_row("Belum lunas", str(jumlah_semua - jumlah_lunas))
    tabel.add_row("Total pendapatan (lunas)", rp(pendapatan))
    tabel.add_row("Tagihan belum dibayar", rp(tagihan))
    tabel.add_row("Spesialisasi tersedia", ", ".join(sorted(spesialis)))
    console.print(tabel)

    if per_dokter:
        print("\nPemeriksaan per dokter:")
        tabel2 = Table()
        tabel2.add_column("Dokter")
        tabel2.add_column("Jumlah", justify="right")
        for nama, jumlah in per_dokter.items():
            tabel2.add_row(nama, str(jumlah))
        console.print(tabel2)

from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from rich.console import Console
from rich.markup import escape
from rich.table import Table
import os

from data import db, simpan_data, buat_kode
from validasi import input_angka, input_teks, input_uang, input_kode
from auth import registrasi

baris = "=" * 60
console = Console()


def judul(teks):
    print(baris)
    print(teks.center(60))
    print(baris)


def rp(angka):
    return "Rp " + f"{int(angka):,}".replace(",", ".")



def tampil_tabel_pasien(daftar):
    os.system("cls")
    tabel = Table(show_lines=False)
    tabel.add_column("Kode")
    tabel.add_column("Nama")
    tabel.add_column("Umur", justify="right")
    tabel.add_column("Keluhan")
    tabel.add_column("Username")
    for kode, p in daftar:
        tabel.add_row(kode, p["nama"], str(p["umur"]), escape(p["keluhan"]), p["username"])
    console.print(tabel)


def tampil_dokter():
    os.system("cls")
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
    os.system("cls")
    tabel = Table()
    tabel.add_column("ID")
    tabel.add_column("Pasien")
    tabel.add_column("Dokter")
    tabel.add_column("Hari")
    tabel.add_column("Total", justify="right")
    tabel.add_column("Status")
    for pm in daftar:
        pasien = db["pasien"].get(pm["kode_pasien"], {"nama": "(dihapus)"})["nama"]
        dokter = db["dokter"][pm["kode_dokter"]]["nama"]
        if pm["lunas"]:
            status = "[green]LUNAS[/green]"
        else:
            status = "[red]BELUM LUNAS[/red]"
        tabel.add_row(pm["id"], pasien, dokter, pm["hari"], rp(pm["total"]), status)
    console.print(tabel)


def tampil_pasien():
    os.system("cls")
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
        daftar = sorted(daftar, key=lambda x: x[1]["nama"].lower())
    elif urutan == 2:
        daftar = sorted(daftar, key=lambda x: x[1]["umur"])
    elif urutan == 3:
        daftar = sorted(daftar, key=lambda x: x[1]["umur"], reverse=True)
    else:
        daftar = sorted(daftar, key=lambda x: x[0])

    print()
    tampil_tabel_pasien(daftar)


def ubah_pasien():
    os.system("cls")
    judul("UBAH DATA PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    tampil_tabel_pasien(db["pasien"].items())
    kode = input_kode("\nKode pasien yang diubah: ", db["pasien"])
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
        db["pasien"][kode]["nama"] = input_teks("Nama baru    : ", mode="huruf")
    elif bagian == "umur":
        db["pasien"][kode]["umur"] = input_angka("Umur baru    : ", 0, 120)
    elif bagian == "keluhan":
        db["pasien"][kode]["keluhan"] = input_teks("Keluhan baru : ", maks=40)
    else:
        return

    simpan_data(db)
    print("Data pasien berhasil diubah.")


def hapus_pasien():
    os.system("cls")
    judul("HAPUS PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    tampil_tabel_pasien(db["pasien"].items())
    kode = input_kode("\nKode pasien yang dihapus: ", db["pasien"])
    if kode is None:
        return

    nama = db["pasien"][kode]["nama"]
    yakin = inquirer.confirm(
        message=f"Hapus {nama} beserta riwayat pemeriksaannya?",
        default=False
    ).execute()

    if yakin:
        del db["pasien"][kode]
        db["pemeriksaan"] = [pm for pm in db["pemeriksaan"] if pm["kode_pasien"] != kode]
        simpan_data(db)
        print("Data pasien dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def cari_pasien():
    os.system("cls")
    judul("CARI PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    kunci = input_teks("Kata kunci (nama/kode): ", maks=30).lower()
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
    os.system("cls")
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


def lihat_dokter():
    os.system("cls")
    judul("DOKTER & JADWAL")
    tampil_dokter()


def buat_pemeriksaan():
    os.system("cls")
    judul("BUAT PEMERIKSAAN")
    if not db["pasien"]:
        print("Tambah pasien terlebih dahulu!")
        return

    tampil_tabel_pasien(db["pasien"].items())
    kode_pasien = input_kode("\nKode pasien: ", db["pasien"])
    if kode_pasien is None:
        return
    pasien = db["pasien"][kode_pasien]

    print()
    tampil_dokter()
    kode_dokter = input_kode("\nKode dokter: ", db["dokter"])
    if kode_dokter is None:
        return
    dokter = db["dokter"][kode_dokter]

    hari = inquirer.select(
        message="Pilih hari praktik: ",
        choices=list(dokter["hari"])
    ).execute()

    biaya = dokter["tarif"]
    if pasien["umur"] <= 5 or pasien["umur"] >= 60:
        diskon = biaya * 20 // 100
    else:
        diskon = 0
    total = biaya - diskon

    id_pm = buat_kode("PM", [pm["id"] for pm in db["pemeriksaan"]])
    db["pemeriksaan"].append({
        "id": id_pm, "kode_pasien": kode_pasien, "kode_dokter": kode_dokter,
        "hari": hari, "biaya": biaya, "diskon": diskon, "total": total,
        "lunas": False,
    })
    simpan_data(db)

    print(f"\nPemeriksaan {id_pm} berhasil dibuat untuk {pasien['nama']}.")
    print(f"Biaya  : {rp(biaya)}")
    print(f"Diskon : {rp(diskon)}")
    print(f"Total  : {rp(total)}  (BELUM LUNAS)")


def lihat_pemeriksaan():
    os.system("cls")
    judul("DAFTAR PEMERIKSAAN")
    if not db["pemeriksaan"]:
        print("Belum ada data pemeriksaan.")
        return
    tampil_tabel_pemeriksaan(db["pemeriksaan"])


def bayar_pemeriksaan():
    os.system("cls")
    judul("PEMBAYARAN")
    belum = [pm for pm in db["pemeriksaan"] if not pm["lunas"]]
    if not belum:
        print("Tidak ada tagihan yang belum lunas.")
        return

    tampil_tabel_pemeriksaan(belum)
    os.system("cls")
    id_pm = inquirer.text(message="\nID pemeriksaan yang dibayar: ").execute().strip().upper()

    target = None
    for pm in belum:
        if pm["id"] == id_pm:
            target = pm
    if target is None:
        print("ID tidak ditemukan atau sudah lunas!")
        return

    print(f"Total tagihan: {rp(target['total'])}")
    bayar = input_uang("Uang bayar    : ")
    if bayar >= target["total"]:
        target["lunas"] = True
        simpan_data(db)
        print(f"Pembayaran berhasil! Kembalian: {rp(bayar - target['total'])}")
    else:
        print(f"Uang kurang {rp(target['total'] - bayar)}. Status tetap BELUM LUNAS.")


def laporan_klinik():
    os.system("cls")
    judul("LAPORAN KLINIK")
    semua = db["pemeriksaan"]
    lunas = [pm for pm in semua if pm["lunas"]]
    pendapatan = sum(pm["total"] for pm in lunas)
    tagihan = sum(pm["total"] for pm in semua if not pm["lunas"])
    spesialis = {d["spesialis"] for d in db["dokter"].values()}

    per_dokter = {}
    for pm in semua:
        nama = db["dokter"][pm["kode_dokter"]]["nama"]
        per_dokter[nama] = per_dokter.get(nama, 0) + 1

    tabel = Table()
    tabel.add_column("Keterangan")
    tabel.add_column("Nilai", justify="right")
    tabel.add_row("Total pasien terdaftar", str(len(db["pasien"])))
    tabel.add_row("Total pemeriksaan", str(len(semua)))
    tabel.add_row("Lunas", str(len(lunas)))
    tabel.add_row("Belum lunas", str(len(semua) - len(lunas)))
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
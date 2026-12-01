# Fungsi tampilan yang dipakai banyak file: bersihkan layar, judul, format rupiah, tabel.
import os

baris = "=" * 60


def bersihkan():
    """Bersihkan layar terminal (Windows: cls, Linux/Mac: clear)."""
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def judul(teks):
    print(baris)
    print(teks.center(60))
    print(baris)


def rp(angka):
    """Ubah 50000 menjadi 'Rp 50.000'."""
    return "Rp " + f"{int(angka):,}".replace(",", ".")


def cetak_tabel(kolom, data, kanan=()):
    """Cetak tabel teks.
    kolom : tuple judul kolom
    data  : list baris, tiap baris berisi nilai per kolom
    kanan : tuple nomor kolom (mulai 0) yang rata kanan, misal angka
    """
    # 1. Ubah semua isi jadi teks dan cari lebar tiap kolom
    isi = []
    for baris_data in data:
        baris_teks = []
        for sel in baris_data:
            baris_teks.append(str(sel))
        isi.append(baris_teks)

    lebar = []
    for nomor, nama in enumerate(kolom):
        terlebar = len(nama)
        for baris_teks in isi:
            if len(baris_teks[nomor]) > terlebar:
                terlebar = len(baris_teks[nomor])
        lebar.append(terlebar)

    # 2. Cetak garis, header, dan isi
    garis = "+"
    for w in lebar:
        garis += "-" * (w + 2) + "+"

    print(garis)
    print(_format_baris(kolom, lebar, kanan))
    print(garis)
    for baris_teks in isi:
        print(_format_baris(baris_teks, lebar, kanan))
    print(garis)


def _format_baris(sel_baris, lebar, kanan):
    hasil = "|"
    for nomor, sel in enumerate(sel_baris):
        if nomor in kanan:
            hasil += " " + str(sel).rjust(lebar[nomor]) + " |"
        else:
            hasil += " " + str(sel).ljust(lebar[nomor]) + " |"
    return hasil

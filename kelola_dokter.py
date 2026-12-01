from data import data_dokter
from util import judul, console, tunggu, table as table_util, rupiah


def tabel_dokter():
    tabel = table_util("Daftar Dokter")
    tabel.add_column("Kode", justify="center")
    tabel.add_column("Nama")
    tabel.add_column("Spesialis")
    tabel.add_column("Hari Praktik")
    tabel.add_column("Tarif", justify="right")

    for kode, d in data_dokter.items():
        tabel.add_row(kode, d["nama"], d["spesialis"], ", ".join(d["hari"]), rupiah(d["tarif"]))

    console.print(tabel)


def tampilkan_dokter():
    judul("DOKTER & JADWAL")
    try:
        if not data_dokter:
            raise ValueError("Data dokter masih kosong.")
        tabel_dokter()
    except ValueError as e:
        console.print(f"\n>> {e}")
    finally:
        tunggu()

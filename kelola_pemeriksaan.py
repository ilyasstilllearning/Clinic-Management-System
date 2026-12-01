from rich.markup import escape
from data import data_pasien, data_dokter, data_pemeriksaan, tambah_pemeriksaan
from kelola_pasien import tabel_pasien
from kelola_dokter import tabel_dokter
from util import judul, console, tunggu, pilih, table as table_util, rupiah
from validasi import minta_kode, cek_pendaftaran


def tabel_pemeriksaan(daftar):
    tabel = table_util("Data Pemeriksaan")
    tabel.add_column("ID")
    tabel.add_column("Pasien")
    tabel.add_column("Dokter")
    tabel.add_column("Hari", justify="center")
    tabel.add_column("Tanggal", justify="center")
    tabel.add_column("Total", justify="right")
    tabel.add_column("Status", justify="center")

    for pm in daftar:
        # pasien yang sudah dihapus tetap tampil sebagai "(dihapus)"
        pasien = data_pasien.get(pm["kode_pasien"], {}).get("nama", "(dihapus)")
        dokter = data_dokter[pm["kode_dokter"]]["nama"]
        if pm["lunas"]:
            status = "[green]LUNAS[/green]"
        else:
            status = "[red]BELUM LUNAS[/red]"
        tabel.add_row(pm["id"], escape(pasien), dokter, pm["hari"], pm.get("tanggal", "-"),
                      rupiah(pm["total"]), status)

    console.print(tabel)


def rincian_pemeriksaan(pm):
    print(f"Tanggal: {pm.get('tanggal', '-')} ({pm['hari']})")
    print(f"Biaya  : {rupiah(pm['biaya'])}")
    print(f"Diskon : {rupiah(pm['diskon'])}")
    print(f"Total  : {rupiah(pm['total'])}  (BELUM LUNAS)")


def buat_pemeriksaan():
    judul("BUAT PEMERIKSAAN")
    try:
        if not data_pasien:
            raise ValueError("Tambah pasien terlebih dahulu!")

        tabel_pasien(data_pasien.items())
        kode_pasien = minta_kode("\nKode pasien", data_pasien, "Kode pasien")

        tabel_dokter()
        kode_dokter = minta_kode("\nKode dokter", data_dokter, "Kode dokter")

        hari = pilih("Pilih hari praktik: ", list(data_dokter[kode_dokter]["hari"]))
        if hari is None:
            raise ValueError("Dibatalkan.")

        cek_pendaftaran(kode_pasien, kode_dokter, hari)
        pm = tambah_pemeriksaan(kode_pasien, kode_dokter, hari)
        print(f"\n>> Pemeriksaan {pm['id']} berhasil dibuat untuk {data_pasien[kode_pasien]['nama']}.")
        rincian_pemeriksaan(pm)
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()


def tampilkan_pemeriksaan():
    judul("DAFTAR PEMERIKSAAN")
    try:
        if not data_pemeriksaan:
            raise ValueError("Belum ada data pemeriksaan.")

        tabel_pemeriksaan(data_pemeriksaan)
        console.print(f"\nTotal pemeriksaan: {len(data_pemeriksaan)}")
    except ValueError as e:
        console.print(f"\n>> {e}")
    finally:
        tunggu()

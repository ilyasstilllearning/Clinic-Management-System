from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
from rich.markup import escape
from data import data_pasien, data_pemeriksaan, simpan
from autentikasi import registrasi
from algoritma import cari_linear, urutkan
from util import baris, reset, judul, console, tunggu, pilih, table as table_util
from validasi import minta_input, minta_kode, cek_nama, cek_umur, cek_keluhan


def tampilan_kelola_pasien():
    while True:
        reset()
        print(baris)
        pilihan = pilih("PILIHAN KELOLA PASIEN: ", [
            Choice(value=1, name="Tambah Pasien"),
            Choice(value=2, name="Tampil Data Pasien"),
            Choice(value=3, name="Ubah Data Pasien"),
            Choice(value=4, name="Hapus Data Pasien"),
            Choice(value=5, name="Cari Pasien"),
            Choice(value=6, name="Kembali Ke Menu Admin"),
            Separator(baris),
        ])
        if pilihan == 1:
            registrasi()
        elif pilihan == 2:
            tampilkan_pasien()
        elif pilihan == 3:
            ubah_pasien()
        elif pilihan == 4:
            hapus_pasien()
        elif pilihan == 5:
            cari_pasien()
        else:  # 6 atau Ctrl+C
            return


def tabel_pasien(daftar):
    tabel = table_util("Data Pasien")
    tabel.add_column("Kode", justify="center")
    tabel.add_column("Nama")
    tabel.add_column("Umur", justify="center")
    tabel.add_column("Keluhan")
    tabel.add_column("Username")

    for kode, p in daftar:
        tabel.add_row(kode, escape(p["nama"]), str(p["umur"]), escape(p["keluhan"]), escape(p["username"]))

    console.print(tabel)


def tampilkan_pasien():
    judul("DATA PASIEN")
    try:
        if not data_pasien:
            raise ValueError("Belum ada data pasien.")

        urutan = pilih("Urutkan berdasarkan: ", [
            Choice(value=1, name="Nama (A-Z)"),
            Choice(value=2, name="Umur (termuda)"),
            Choice(value=3, name="Umur (tertua)"),
            Choice(value=4, name="Kode"),
        ])
        if urutan is None:
            raise ValueError("Dibatalkan.")

        # tiap pilihan: (fungsi kunci pengurutan, apakah terbalik)
        aturan = {
            1: (lambda x: x[1]["nama"].lower(), False),
            2: (lambda x: x[1]["umur"], False),
            3: (lambda x: x[1]["umur"], True),
            4: (lambda x: x[0], False),
        }
        kunci, terbalik = aturan[urutan]
        daftar = urutkan(list(data_pasien.items()), kunci, terbalik)

        tabel_pasien(daftar)
        console.print(f"\nTotal pasien: {len(daftar)}")
    except ValueError as e:
        console.print(f"\n>> {e}")
    finally:
        tunggu()


def ubah_pasien():
    judul("UBAH DATA PASIEN")
    try:
        if not data_pasien:
            raise ValueError("Belum ada data pasien.")

        tabel_pasien(data_pasien.items())
        kode = minta_kode("\nKode pasien yang diubah", data_pasien, "Kode pasien")
        pasien = data_pasien[kode]

        print("\nKosongkan jika tidak diubah")
        nama = minta_input(f"Nama [{pasien['nama']}]: ", cek_nama, boleh_kosong=True)
        umur = minta_input(f"Umur [{pasien['umur']}]: ", cek_umur, boleh_kosong=True)
        keluhan = minta_input(f"Keluhan [{pasien['keluhan']}]: ", cek_keluhan, boleh_kosong=True)

        pasien["nama"] = nama or pasien["nama"]
        if umur is not None:  # umur 0 tetap valid
            pasien["umur"] = umur
        pasien["keluhan"] = keluhan or pasien["keluhan"]
        simpan()

        print("\n>> Data pasien berhasil diubah!")
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()


def hapus_pasien():
    judul("HAPUS DATA PASIEN")
    try:
        if not data_pasien:
            raise ValueError("Belum ada data pasien.")

        tabel_pasien(data_pasien.items())
        kode = minta_kode("\nKode pasien yang dihapus", data_pasien, "Kode pasien")
        pasien = data_pasien[kode]

        konfirmasi = input(
            f"\nHapus {pasien['nama']} beserta tagihan yang belum lunas? "
            "(riwayat lunas tetap disimpan untuk rekap) (y/n): "
        ).strip().lower()
        if konfirmasi == "y":
            del data_pasien[kode]
            # [:] supaya list aslinya yang diubah. Pemeriksaan lunas dipertahankan agar pendapatan tidak hilang.
            data_pemeriksaan[:] = [
                pm for pm in data_pemeriksaan
                if pm["kode_pasien"] != kode or pm["lunas"]
            ]
            simpan()
            print("\n>> Data pasien berhasil dihapus!")
        else:
            print("\n>> Penghapusan dibatalkan.")
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()


def cari_pasien():
    judul("CARI PASIEN")
    try:
        if not data_pasien:
            raise ValueError("Belum ada data pasien.")

        kunci = input("Kata kunci (nama/kode): ").strip().lower()
        if kunci == "":
            raise ValueError("Kata kunci tidak boleh kosong.")
        if len(kunci) > 30:
            raise ValueError("Kata kunci maksimal 30 karakter.")

        hasil = cari_linear(
            list(data_pasien.items()),
            lambda item: kunci in item[1]["nama"].lower() or kunci == item[0].lower(),
        )
        if not hasil:
            raise ValueError("Data tidak ditemukan.")

        tabel_pasien(hasil)
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()

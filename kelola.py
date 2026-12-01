# Fitur-fitur admin (sebagian dipakai user juga):
# tabel, kelola pasien (CRUD, cari, urut), pemeriksaan, pembayaran, laporan.
from data import db, simpan_data, tambah_pemeriksaan
from validasi import (input_angka, input_teks, input_uang, input_kode, tampilkan_menu,
                      pilih_opsi, konfirmasi, cek_pemeriksaan, punya_tagihan)
from auth import registrasi
from tampilan import judul, rp, bersihkan, cetak_tabel


# ---------------------------------------------------------------
# Tabel (hanya menampilkan, tidak membersihkan layar)
# ---------------------------------------------------------------

def tampil_tabel_pasien(daftar):
    """daftar berisi pasangan (kode, data_pasien)."""
    data_tabel = []
    for kode, p in daftar:
        data_tabel.append((kode, p["nama"], p["umur"], p["keluhan"], p["username"]))
    cetak_tabel(("Kode", "Nama", "Umur", "Keluhan", "Username"), data_tabel, kanan=(2,))


def tampil_dokter():
    data_tabel = []
    for kode, d in db["dokter"].items():
        data_tabel.append((kode, d["nama"], d["spesialis"], ", ".join(d["hari"]), rp(d["tarif"])))
    cetak_tabel(("Kode", "Nama", "Spesialis", "Hari Praktik", "Tarif"), data_tabel, kanan=(4,))


def tampil_tabel_pemeriksaan(daftar):
    data_tabel = []
    for pm in daftar:
        nama_pasien = db["pasien"][pm["kode_pasien"]]["nama"]
        nama_dokter = db["dokter"][pm["kode_dokter"]]["nama"]
        if pm["lunas"]:
            status = "LUNAS"
        else:
            status = "BELUM LUNAS"
        data_tabel.append((pm["id"], nama_pasien, nama_dokter, pm["hari"], rp(pm["total"]), status))
    cetak_tabel(("ID", "Pasien", "Dokter", "Hari", "Total", "Status"), data_tabel, kanan=(4,))


# ---------------------------------------------------------------
# Algoritma sorting dan searching
# ---------------------------------------------------------------

def nilai_urut(item, atribut):
    """Ambil nilai yang dipakai untuk membandingkan. item = (kode, data_pasien)."""
    kode, pasien = item
    if atribut == "kode":
        return kode
    if atribut == "nama":
        return pasien["nama"].lower()
    return pasien[atribut]            # misal "umur"


def urutkan_pasien(daftar, atribut, menurun=False):
    """SORTING: Bubble Sort. Bandingkan dua data bersebelahan, tukar jika urutannya salah,
    ulangi sampai seluruh data terurut. Hasilnya list baru (data asli tidak berubah)."""
    hasil = list(daftar)
    n = len(hasil)
    for i in range(n - 1):
        for j in range(n - 1 - i):
            a = nilai_urut(hasil[j], atribut)
            b = nilai_urut(hasil[j + 1], atribut)
            if (menurun and a < b) or (not menurun and a > b):
                hasil[j], hasil[j + 1] = hasil[j + 1], hasil[j]
    return hasil


def cari_data_pasien(kunci):
    """SEARCHING: Linear Search. Periksa pasien satu per satu dari awal sampai akhir.
    Cocok jika kunci ada di nama, ada di keluhan, atau sama persis dengan kode."""
    hasil = []
    for kode, p in db["pasien"].items():
        if kunci in p["nama"].lower() or kunci in p["keluhan"].lower() or kunci == kode.lower():
            hasil.append((kode, p))
    return hasil


# ---------------------------------------------------------------
# Kelola pasien
# ---------------------------------------------------------------

def tampil_pasien():
    bersihkan()
    judul("DATA PASIEN")
    if not db["pasien"]:
        print("Belum ada data pasien.")
        return

    nomor = pilih_opsi("Urutkan berdasarkan:",
                       ("Nama (A-Z)", "Umur (termuda)", "Umur (tertua)", "Kode"))
    daftar = list(db["pasien"].items())
    if nomor == 1:
        daftar = urutkan_pasien(daftar, "nama")
    elif nomor == 2:
        daftar = urutkan_pasien(daftar, "umur")
    elif nomor == 3:
        daftar = urutkan_pasien(daftar, "umur", menurun=True)
    else:
        daftar = urutkan_pasien(daftar, "kode")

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

    nomor = pilih_opsi("Bagian yang diubah:", ("Nama", "Umur", "Keluhan", "Batal"))
    if nomor == 1:
        db["pasien"][kode]["nama"] = input_teks("Nama baru    : ", mode="huruf", minimal=3)
    elif nomor == 2:
        db["pasien"][kode]["umur"] = input_angka("Umur baru    : ", 0, 120)
    elif nomor == 3:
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
    if not konfirmasi(f"Hapus {nama} beserta riwayat pemeriksaannya?", default=False):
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

    kunci = input_teks("Kata kunci (nama/kode/keluhan): ", maks=30,
                       petunjuk="(sebagian nama/keluhan, atau kode lengkap seperti P001) ").lower()
    hasil = cari_data_pasien(kunci)

    print()
    if hasil:
        tampil_tabel_pasien(hasil)
    else:
        print("Data tidak ditemukan.")


def kelola_pasien():
    bersihkan()
    while True:
        pilihan = tampilkan_menu("Kelola Pasien", (
            "Tambah pasien", "Tampilkan pasien", "Ubah data pasien",
            "Hapus pasien", "Cari pasien", "Kembali"))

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

    daftar_hari = db["dokter"][kode_dokter]["hari"]
    nomor = pilih_opsi("Pilih hari praktik:", daftar_hari)
    hari = daftar_hari[nomor - 1]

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
    id_pm = input_kode("ID pemeriksaan yang dibayar: ", belum, petunjuk="(contoh: PM001) ")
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

    # Perhitungan dengan hasil desimal (float)
    persen_lunas = 0.0
    if jumlah_semua > 0:
        persen_lunas = jumlah_lunas / jumlah_semua * 100
    rata_umur = None
    if db["pasien"]:
        total_umur = 0
        for p in db["pasien"].values():
            total_umur += p["umur"]
        rata_umur = total_umur / len(db["pasien"])

    spesialis = set()   # set: spesialisasi yang sama hanya dihitung sekali
    for d in db["dokter"].values():
        spesialis.add(d["spesialis"])

    data_tabel = [
        ("Total pasien terdaftar", len(db["pasien"])),
        ("Rata-rata umur pasien", "-" if rata_umur is None else f"{rata_umur:.1f} tahun"),
        ("Total pemeriksaan", jumlah_semua),
        ("Lunas", jumlah_lunas),
        ("Belum lunas", jumlah_semua - jumlah_lunas),
        ("Persentase lunas", f"{persen_lunas:.1f}%"),
        ("Total pendapatan (lunas)", rp(pendapatan)),
        ("Tagihan belum dibayar", rp(tagihan)),
        ("Spesialisasi tersedia", ", ".join(sorted(spesialis))),
    ]
    cetak_tabel(("Keterangan", "Nilai"), data_tabel, kanan=(1,))

    if per_dokter:
        print("\nPemeriksaan per dokter:")
        data_dokter = []
        for nama, jumlah in per_dokter.items():
            data_dokter.append((nama, jumlah))
        cetak_tabel(("Dokter", "Jumlah"), data_dokter, kanan=(1,))

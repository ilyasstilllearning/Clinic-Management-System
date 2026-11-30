
from data import db
from validasi import input_teks
from tampilan import judul, rp, pilih_menu


def tampilkan_dokter(daftar=None):
    if daftar is None:
        daftar = list(db["dokter"].items())
    print(f"{'Kode':<6}{'Nama':<12}{'Spesialis':<12}{'Hari Praktik':<30}{'Tarif':<10}")
    print("-" * 70)
    for kode, d in daftar:
        print(f"{kode:<6}{d['nama']:<12}{d['spesialis']:<12}"
              f"{', '.join(d['hari']):<30}{rp(d['tarif']):<10}")


def lihat_dokter():
    judul("DOKTER & JADWAL")
    aksi = pilih_menu("Pilih tampilan:", [
        (1, "Semua dokter"), (2, "Cari (nama/spesialis)"),
        (3, "Urutkan tarif termurah"), (4, "Urutkan tarif termahal"),
        (5, "Urutkan nama (A-Z)"),
    ])
    daftar = list(db["dokter"].items())
    if aksi == 2:                            
        kunci = input_teks("Kata kunci: ", maks=20).lower()
        daftar = [(k, d) for k, d in daftar
                  if kunci in d["nama"].lower() or kunci in d["spesialis"].lower()]
        if not daftar:
            print("\nDokter tidak ditemukan.")
            return
    elif aksi == 3:
        daftar = sorted(daftar, key=lambda x: x[1]["tarif"])
    elif aksi == 4:
        daftar = sorted(daftar, key=lambda x: x[1]["tarif"], reverse=True)
    elif aksi == 5:
        daftar = sorted(daftar, key=lambda x: x[1]["nama"].lower())
    print()
    tampilkan_dokter(daftar)
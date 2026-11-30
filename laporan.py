
from data import db
from tampilan import judul, rp


def laporan_klinik():
    judul("LAPORAN KLINIK")
    pm = db["pemeriksaan"]
    lunas = [x for x in pm if x["lunas"]]
    pendapatan = sum(x["total"] for x in lunas)
    tagihan = sum(x["total"] for x in pm if not x["lunas"])
    spesialis = {d["spesialis"] for d in db["dokter"].values()}     
    per_dokter = {}                                                   
    for x in pm:
        nama = db["dokter"][x["kode_dokter"]]["nama"]
        per_dokter[nama] = per_dokter.get(nama, 0) + 1

    print(f"Total pasien terdaftar   : {len(db['pasien'])}")
    print(f"Total pemeriksaan        : {len(pm)}")
    print(f"Lunas / Belum lunas      : {len(lunas)} / {len(pm) - len(lunas)}")
    print(f"Total pendapatan (lunas) : {rp(pendapatan)}")
    print(f"Tagihan belum dibayar    : {rp(tagihan)}")
    print(f"Spesialisasi tersedia    : {', '.join(sorted(spesialis))}")
    if per_dokter:
        print("\nPemeriksaan per dokter:")
        for nama, jumlah in per_dokter.items():
            print(f"  - {nama:<12}: {jumlah}")
    else:
        print("\nBelum ada data pemeriksaan.")
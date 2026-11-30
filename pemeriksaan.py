
from InquirerPy import inquirer

from data import db, simpan_data, buat_kode
from validasi import input_uang, input_kode
from tampilan import judul, rp, pilih_menu
from dokter import tampilkan_dokter
from pasien import tampilkan_tabel_pasien


def tampilkan_pemeriksaan(daftar):
    print(f"{'ID':<7}{'Pasien':<16}{'Dokter':<11}{'Hari':<9}{'Total':<13}{'Status':<12}")
    print("-" * 68)
    for pm in daftar:
        pasien = db["pasien"].get(pm["kode_pasien"], {"nama": "(dihapus)"})["nama"]
        dokter = db["dokter"][pm["kode_dokter"]]["nama"]
        status = "LUNAS" if pm["lunas"] else "BELUM LUNAS"
        print(f"{pm['id']:<7}{pasien:<16}{dokter:<11}{pm['hari']:<9}{rp(pm['total']):<13}{status:<12}")


def buat_pemeriksaan(kode_pasien):
    pasien = db["pasien"][kode_pasien]
    tampilkan_dokter()
    kode_dokter = input_kode("\nKode dokter: ", db["dokter"])
    if kode_dokter is None:
        return
    dokter = db["dokter"][kode_dokter]
    hari = pilih_menu("Pilih hari praktik:", [(h, h) for h in dokter["hari"]])

    biaya = dokter["tarif"]
    diskon = biaya * 20 // 100 if (pasien["umur"] <= 5 or pasien["umur"] >= 60) else 0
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
    print(f"Total  : {rp(total)}  (status: BELUM LUNAS)")


def buat_pemeriksaan_admin():
    judul("BUAT PEMERIKSAAN")
    if not db["pasien"]:
        print("Tambah pasien terlebih dahulu!")
        return
    tampilkan_tabel_pasien(db["pasien"].items())
    kode = input_kode("\nKode pasien: ", db["pasien"])
    if kode is not None:
        print()
        buat_pemeriksaan(kode)


def lihat_pemeriksaan():
    judul("DAFTAR PEMERIKSAAN")
    if not db["pemeriksaan"]:
        print("Belum ada data pemeriksaan.")
        return
    filter_status = pilih_menu("Tampilkan:", [
        (1, "Semua"), (2, "Belum lunas"), (3, "Lunas"),
    ])
    daftar = db["pemeriksaan"]
    if filter_status == 2:                            
        daftar = [pm for pm in daftar if not pm["lunas"]]
    elif filter_status == 3:
        daftar = [pm for pm in daftar if pm["lunas"]]
    print()
    if daftar:
        tampilkan_pemeriksaan(daftar)
    else:
        print("Data tidak ditemukan.")


def bayar_pemeriksaan():
    judul("PEMBAYARAN")
    belum = [pm for pm in db["pemeriksaan"] if not pm["lunas"]]
    if not belum:
        print("Tidak ada tagihan yang belum lunas.")
        return
    tampilkan_pemeriksaan(belum)
    id_pm = inquirer.text(message="\nID pemeriksaan yang dibayar: ").execute().strip().upper()
    target = next((pm for pm in belum if pm["id"] == id_pm), None) 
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
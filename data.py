# Semua urusan data: baca/simpan database.json dan hitung tagihan.
#
# Struktur data (dictionary bertingkat):
# db = {
#   "admin":       {"username": ..., "password": ...},
#   "pasien":      {"P001": {"nama":..., "umur":..., "keluhan":..., "username":..., "password":...}},
#   "dokter":      {"D1": {"nama":..., "spesialis":..., "hari": (tuple), "tarif": ...}},
#   "pemeriksaan": [ {"id":..., "kode_pasien":..., "kode_dokter":..., "hari":...,
#                      "biaya":..., "diskon":..., "total":..., "lunas": True/False}, ... ]
# }
import json
import os

FILE_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.json")
DISKON_KHUSUS = 0.20   # diskon 20% (float) untuk balita dan lansia


def data_awal():
    """Isi database kalau file database.json belum ada."""
    return {
        "admin": {"username": "admin", "password": "admin123"},
        "pasien": {},
        "dokter": {
            "D1": {"nama": "dr. Sari", "spesialis": "Umum",
                   "hari": ("Senin", "Rabu", "Jumat"), "tarif": 50000},
            "D2": {"nama": "dr. Andi", "spesialis": "Gigi",
                   "hari": ("Selasa", "Kamis"), "tarif": 75000},
            "D3": {"nama": "dr. Rina", "spesialis": "Anak",
                   "hari": ("Senin", "Kamis", "Sabtu"), "tarif": 60000},
        },
        "pemeriksaan": [],
    }


def simpan_data(data):
    try:
        with open(FILE_DB, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except OSError:
        print("Peringatan: data gagal disimpan ke database.json!")


def muat_data():
    # File belum ada -> buat baru
    if not os.path.exists(FILE_DB):
        data = data_awal()
        simpan_data(data)
        return data

    # File ada -> baca, pastikan semua bagian ada, ubah "hari" kembali jadi tuple
    try:
        with open(FILE_DB, "r", encoding="utf-8") as f:
            data = json.load(f)
        for kunci in ("admin", "pasien", "dokter", "pemeriksaan"):
            if kunci not in data:
                raise KeyError(kunci)
        for dokter in data["dokter"].values():
            dokter["hari"] = tuple(dokter["hari"])   # JSON hanya mengenal list
        return data
    except (ValueError, KeyError, TypeError, AttributeError, OSError):
        print("Database rusak/tidak lengkap. File lama dicadangkan, database baru dibuat.")
        try:
            os.replace(FILE_DB, FILE_DB + ".rusak")
        except OSError:
            pass
        data = data_awal()
        simpan_data(data)
        return data


def buat_kode(awalan, daftar_kode):
    """Buat kode berikutnya. Contoh: awalan 'P', kode lama P001, P003 -> 'P004'."""
    terbesar = 0
    for kode in daftar_kode:
        angka = kode[len(awalan):]
        if angka.isdigit() and int(angka) > terbesar:
            terbesar = int(angka)
    return f"{awalan}{terbesar + 1:03d}"


def hitung_tagihan(umur, tarif):
    """Diskon 20% untuk umur <= 5 atau >= 60. Hasil: (biaya, diskon, total)."""
    if umur <= 5 or umur >= 60:
        diskon = round(tarif * DISKON_KHUSUS)
    else:
        diskon = 0
    return tarif, diskon, tarif - diskon


db = muat_data()   # data dibaca sekali, lalu dipakai bersama oleh semua file


def tambah_pemeriksaan(kode_pasien, kode_dokter, hari):
    """Simpan pemeriksaan baru (belum lunas) dan kembalikan datanya."""
    umur = db["pasien"][kode_pasien]["umur"]
    tarif = db["dokter"][kode_dokter]["tarif"]
    biaya, diskon, total = hitung_tagihan(umur, tarif)

    id_pm = buat_kode("PM", [pm["id"] for pm in db["pemeriksaan"]])
    pm = {
        "id": id_pm, "kode_pasien": kode_pasien, "kode_dokter": kode_dokter,
        "hari": hari, "biaya": biaya, "diskon": diskon, "total": total,
        "lunas": False,
    }
    db["pemeriksaan"].append(pm)
    simpan_data(db)
    return pm

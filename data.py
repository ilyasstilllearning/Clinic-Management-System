
import json
import os

FILE_DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.json")


def data_awal():
    return {
        "admin": {"username": "admin", "password": "admin123"},
        "pasien": {},        # {"P001": {nama, umur, keluhan, username, password}}
        "dokter": {          # hari praktik berupa tuple (data tetap)
            "D1": {"nama": "dr. Sari", "spesialis": "Umum",
                   "hari": ("Senin", "Rabu", "Jumat"), "tarif": 50000},
            "D2": {"nama": "dr. Andi", "spesialis": "Gigi",
                   "hari": ("Selasa", "Kamis"), "tarif": 75000},
            "D3": {"nama": "dr. Rina", "spesialis": "Anak",
                   "hari": ("Senin", "Kamis", "Sabtu"), "tarif": 60000},
        },
        "pemeriksaan": [],   # list of dict
    }


def simpan_data(data):
    """Tulis ke file sementara dulu, baru ditukar, agar file tidak rusak
    jika program mati di tengah penulisan."""
    sementara = FILE_DB + ".tmp"
    with open(sementara, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    os.replace(sementara, FILE_DB)


def muat_data():
    if not os.path.exists(FILE_DB):
        data = data_awal()
        simpan_data(data)
        return data
    try:
        with open(FILE_DB, "r", encoding="utf-8") as f:
            data = json.load(f)
        for kunci in ("admin", "pasien", "dokter", "pemeriksaan"):
            if kunci not in data:
                raise KeyError(kunci)
    except (json.JSONDecodeError, KeyError, OSError):
        print("Database rusak/tidak lengkap. File lama dicadangkan, database baru dibuat.")
        try:
            os.replace(FILE_DB, FILE_DB + ".rusak")
        except OSError:
            pass
        data = data_awal()
        simpan_data(data)
        return data
    for dokter in data["dokter"].values():
        dokter["hari"] = tuple(dokter["hari"])
    return data


def buat_kode(awalan, daftar_kode, lebar=3):
    angka = [int(k[len(awalan):]) for k in daftar_kode if k[len(awalan):].isdigit()]
    return f"{awalan}{max(angka, default=0) + 1:0{lebar}d}"


db = muat_data()
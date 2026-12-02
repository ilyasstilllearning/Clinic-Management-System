import json
from datetime import date, timedelta
from pathlib import Path

FILE = Path(__file__).with_name("database.json")

BATAS_DISKON = (5, 60)
NAMA_HARI = ("Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu")
PERSEN_DISKON = 0.2

DATA_AWAL = {
    "admin": {"username": "admin", "password": "admin123"},
    "pasien": {},
    "dokter": {
        "D1": {"nama": "dr. Sari", "spesialis": "Umum",
               "hari": ["Senin", "Rabu", "Jumat"], "tarif": 50000},
        "D2": {"nama": "dr. Andi", "spesialis": "Gigi",
               "hari": ["Selasa", "Kamis"], "tarif": 75000},
        "D3": {"nama": "dr. Rina", "spesialis": "Anak",
               "hari": ["Senin", "Kamis", "Sabtu"], "tarif": 60000},
    },
    "pemeriksaan": [],
}


def _tulis(isi):
    with FILE.open("w", encoding="utf-8") as f:
        json.dump(isi, f, indent=4, ensure_ascii=False)


def muat():
    if not FILE.exists():
        _tulis(DATA_AWAL)
    try:
        with FILE.open("r", encoding="utf-8") as f:
            isi = json.load(f)
        if not isinstance(isi, dict):
            raise ValueError("isi file bukan objek JSON")
        for kunci in DATA_AWAL:
            if kunci not in isi:
                raise KeyError(kunci)
        return isi
    except (ValueError, KeyError, OSError) as e:
        cadangan = FILE.with_name("database_rusak.json")
        try:
            FILE.replace(cadangan)
        except OSError:
            pass
        print(f">> database.json rusak ({e!r}). Dicadangkan ke {cadangan.name}, data direset.")
        _tulis(DATA_AWAL)
        return json.loads(json.dumps(DATA_AWAL))


data = muat()
admin = data["admin"]
data_pasien = data["pasien"]
data_dokter = data["dokter"]
data_pemeriksaan = data["pemeriksaan"]


def simpan():
    _tulis(data)


def buat_kode(awalan, daftar_kode, lebar=3):
    angka = [int(k[len(awalan):]) for k in daftar_kode if k[len(awalan):].isdigit()]
    return f"{awalan}{max(angka, default=0) + 1:0{lebar}d}"


def kode_pasien_baru():
    terpakai = list(data_pasien) + [pm["kode_pasien"] for pm in data_pemeriksaan]
    return buat_kode("P", terpakai)


def tanggal_praktik(hari):
    hari_ini = date.today()
    selisih = (NAMA_HARI.index(hari) - hari_ini.weekday()) % 7
    return (hari_ini + timedelta(days=selisih)).isoformat()


def hitung_diskon(umur, tarif):
    batas_anak, batas_lansia = BATAS_DISKON
    diskon = round(tarif * PERSEN_DISKON) if umur <= batas_anak or umur >= batas_lansia else 0
    return diskon, tarif - diskon


def tambah_pemeriksaan(kode_pasien, kode_dokter, hari):
    umur = data_pasien[kode_pasien]["umur"]
    biaya = data_dokter[kode_dokter]["tarif"]
    diskon, total = hitung_diskon(umur, biaya)
    pm = {
        "id": buat_kode("PM", [x["id"] for x in data_pemeriksaan]),
        "kode_pasien": kode_pasien,
        "kode_dokter": kode_dokter,
        "hari": hari,
        "tanggal": tanggal_praktik(hari),
        "biaya": biaya,
        "diskon": diskon,
        "total": total,
        "lunas": False,
    }
    data_pemeriksaan.append(pm)
    simpan()
    return pm

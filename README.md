# Clinic Management System

Proyek Tugas Akhir Pengganti UAS — Algoritma dan Pemrograman Dasar
Aplikasi console (terminal) berbasis Python untuk mengelola pasien, jadwal dokter,
pemeriksaan, pembayaran, dan laporan klinik.

## Cara menjalankan

1. Pastikan Python 3.8 atau lebih baru terpasang (`python --version`).
2. Buka terminal di folder proyek ini.
3. Jalankan:

   ```
   python main.py
   ```

Tidak perlu menginstal library tambahan: hanya memakai library bawaan Python
(`json`, `os`, `getpass`). Saat pertama dijalankan, file `database.json` dibuat otomatis.

> Disarankan dijalankan di Command Prompt / PowerShell / Terminal.
> Di editor tertentu (misalnya IDLE) input password bisa terlihat saat diketik.

## Akun

| Peran | Username | Password |
|-------|----------|----------|
| Admin | `admin`  | `admin123` |
| Pasien | daftar sendiri lewat menu **Registrasi** | sesuai yang dibuat |

## Fitur

**Admin**
- Kelola pasien: tambah, tampilkan (dengan pilihan urutan), ubah, hapus, cari
- Lihat dokter & jadwal praktik
- Buat pemeriksaan untuk pasien (diskon otomatis, cek kuota)
- Daftar pemeriksaan dan pembayaran (hitung kembalian)
- Laporan klinik (pendapatan, tagihan, rata-rata umur, persentase lunas, jumlah per dokter)

**Pasien (user)**
- Registrasi dan login
- Lihat dokter & jadwal, daftar periksa sendiri
- Riwayat pemeriksaan dan pembayaran tagihan
- Ubah password

**Aturan perhitungan**
- Biaya pemeriksaan = tarif dokter.
- Pasien berumur ≤ 5 tahun atau ≥ 60 tahun mendapat diskon 20%.
- Total = biaya − diskon. Kembalian = uang bayar − total.
- Satu dokter maksimal 5 pemeriksaan belum lunas per hari praktik, dan satu pasien tidak
  boleh punya dua pemeriksaan belum lunas di dokter dan hari yang sama.

## Struktur file

| File | Isi |
|------|-----|
| `main.py` | Titik awal program dan menu utama |
| `auth.py` | Login admin, login user, registrasi |
| `admin.py` | Menu admin |
| `user.py` | Menu dan fitur pasien |
| `kelola.py` | Fitur utama: CRUD pasien, cari, urut, pemeriksaan, pembayaran, laporan |
| `validasi.py` | Semua input (`input()`), validasi, dan pengecekan aturan |
| `data.py` | Struktur data, baca/simpan `database.json`, hitung tagihan |
| `tampilan.py` | Bersihkan layar, judul, format rupiah, cetak tabel |

## Struktur data

Data utama disimpan dalam dictionary bertingkat (`db` di `data.py`):

```python
db = {
    "admin":  {"username": "admin", "password": "admin123"},
    "pasien": {"P001": {"nama": "Budi", "umur": 70, "keluhan": "pusing",
                        "username": "budi99", "password": "..."}},
    "dokter": {"D1": {"nama": "dr. Sari", "spesialis": "Umum",
                      "hari": ("Senin", "Rabu", "Jumat"), "tarif": 50000}},
    "pemeriksaan": [{"id": "PM001", "kode_pasien": "P001", "kode_dokter": "D1",
                     "hari": "Senin", "biaya": 50000, "diskon": 10000,
                     "total": 40000, "lunas": True}],
}
```

## Pemetaan konsep wajib ke kode

| Konsep | Lokasi |
|--------|--------|
| `int`, `float`, `str`, `bool` | `int`: umur, tarif. `float`: `DISKON_KHUSUS = 0.20` di `data.py`, rata-rata umur dan persentase lunas di `laporan_klinik`. `str`: nama, keluhan. `bool`: field `lunas` |
| Operator aritmatika, perbandingan, logika, assignment | `hitung_tagihan` (data.py), `proses_pembayaran` (kelola.py), `cek_pemeriksaan` (validasi.py) |
| `input()` dan `print()` | Semua fungsi `input_*` di `validasi.py`, login di `auth.py` |
| Percabangan `if / elif / else` | Semua menu (`menu_utama`, `menu_admin`, `menu_user`, `kelola_pasien`) |
| Perulangan `for` dan `while` | `while True` pada menu dan validasi input; `for` pada tabel, laporan, bubble sort |
| String | `strip`, `lower`, `title`, `isalpha`, `isalnum`, `replace`, `join`, `center`, `ljust`, `rjust`, f-string |
| List | `db["pemeriksaan"]`, hasil pencarian, daftar menu |
| Tuple | `hari` praktik dokter (`data.py`), daftar opsi menu (`("Tambah pasien", ...)`) |
| Dictionary | `db`, data tiap pasien dan dokter, `per_dokter` di laporan |
| Set | `terpakai` (username unik) di `registrasi`; `spesialis` di `laporan_klinik` |
| Function (`def`, parameter, `return`) | Lebih dari 50 fungsi, misalnya `hitung_tagihan(umur, tarif)` mengembalikan `(biaya, diskon, total)` |
| Searching | `cari_data_pasien` (Linear Search, `kelola.py`) |
| Sorting | `urutkan_pasien` (Bubble Sort, `kelola.py`) |
| Error handling | `ke_angka` (try-except `ValueError`) di `validasi.py`; `muat_data` dan `simpan_data` di `data.py`; `KeyboardInterrupt` di `main.py` |
| Validasi input | `input_angka`, `input_teks`, `input_password`, `input_uang`, `input_kode`, `konfirmasi` |
| Struktur data bertingkat | `db` (dictionary berisi dictionary dan list) |

## Algoritma singkat

**Bubble Sort (`urutkan_pasien`)**
```
salin daftar ke hasil
ulangi i dari 0 sampai n-2:
    ulangi j dari 0 sampai n-2-i:
        jika hasil[j] harus berada setelah hasil[j+1]:
            tukar hasil[j] dan hasil[j+1]
kembalikan hasil
```

**Linear Search (`cari_data_pasien`)**
```
hasil = kosong
untuk setiap pasien dari awal sampai akhir:
    jika kunci ada di nama, ada di keluhan, atau sama dengan kode:
        tambahkan pasien ke hasil
kembalikan hasil
```

**Pembayaran (`proses_pembayaran`)**
```
tampilkan total tagihan
baca uang bayar (validasi: angka bulat 1 - 100.000.000)
jika uang bayar >= total:
    tandai lunas, simpan, tampilkan kembalian = uang bayar - total
jika tidak:
    tampilkan kekurangan, status tetap belum lunas
```

# Clinic Manage - Sistem Manajemen Klinik

Aplikasi console Python untuk pendaftaran pasien, jadwal dokter, pemeriksaan, pembayaran, dan rekapitulasi.

## Instalasi
```
pip install InquirerPy rich pwinput
```

## Menjalankan
```
python main.py
```

## Akun
- Admin: `admin` / `admin123`
- Pasien: daftar lewat menu "Registrasi Akun Baru"

## Fitur
- Admin: CRUD pasien (tambah, tampil + urut, ubah, hapus, cari), lihat dokter, buat pemeriksaan, pembayaran, rekapitulasi.
- Pasien: lihat dokter, daftar periksa, riwayat dan bayar tagihan.
- Diskon 20% untuk pasien umur <= 5 atau >= 60 tahun.
- Tanggal pemeriksaan = tanggal terdekat dari hari praktik yang dipilih. Satu pasien hanya sekali per dokter per tanggal; kuota 5 pasien per dokter per tanggal.
- Hapus pasien: tagihan belum lunas ikut dihapus, riwayat lunas tetap tersimpan untuk rekap.
- Ctrl+C membatalkan input / kembali ke menu. Input kode dikosongkan = batal.
- Jika `database.json` rusak, otomatis dicadangkan ke `database_rusak.json` dan data direset.

## Struktur file
`main.py` menu utama, `autentikasi.py` login/registrasi, `admin.py` dan `user.py` menu peran, `kelola_*.py` dan `fitur_user.py` fitur, `algoritma.py` searching (linear) dan sorting (insertion sort) buatan sendiri, `data.py` penyimpanan JSON, `validasi.py` validasi input, `util.py` helper tampilan, `database.json` data.

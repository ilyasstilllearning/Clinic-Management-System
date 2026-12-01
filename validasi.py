# Semua fungsi input (memakai input()) + validasi + pengecekan aturan.
import getpass

from tampilan import baris

KUOTA_PER_HARI = 5
MAKS_UANG = 100_000_000


def info(*bagian):
    """Gabungkan petunjuk jadi '(a, b, c)'."""
    return "(" + ", ".join(bagian) + ")"


def ke_angka(teks):
    """Ubah teks jadi angka bulat. Kalau bukan angka valid, hasilnya None."""
    if "_" in teks or not teks.isascii():
        return None
    try:
        return int(teks)
    except ValueError:
        return None


def input_angka(pesan, minimum, maksimum):
    petunjuk = info("angka bulat", f"{minimum}-{maksimum}")
    while True:
        teks = input(f"{pesan}{petunjuk} ").strip()
        nilai = ke_angka(teks)
        if nilai is None:
            print("Input harus berupa angka bulat!")
        elif nilai < minimum or nilai > maksimum:
            print(f"Angka harus antara {minimum} sampai {maksimum}!")
        else:
            return nilai


def input_uang(pesan):
    batas = f"{MAKS_UANG:,}".replace(",", ".")
    petunjuk = info("angka bulat tanpa titik", f"1-{batas}")
    while True:
        teks = input(f"{pesan}{petunjuk} ").strip()
        nilai = ke_angka(teks)
        if nilai is None:
            print("Input harus berupa angka bulat!")
        elif nilai <= 0 or nilai > MAKS_UANG:
            print(f"Nominal harus 1 sampai {batas}!")
        else:
            return nilai


def buat_petunjuk(maks, mode, minimal):
    """Teks petunjuk di samping pertanyaan, contoh: (hanya huruf dan spasi, 3-30 karakter)."""
    bagian = []
    if mode == "huruf":
        bagian.append("hanya huruf dan spasi")
    elif mode == "username":
        bagian.append("huruf dan angka tanpa spasi")
        minimal = max(minimal, 4)
    if minimal > 1:
        bagian.append(f"{minimal}-{maks} karakter")
    else:
        bagian.append(f"maks {maks} karakter")
    return info(*bagian)


def input_teks(pesan, maks=30, mode=None, minimal=1, petunjuk=None):
    """mode: None (bebas), "huruf" (huruf & spasi), atau "username" (huruf & angka)."""
    if petunjuk is None:
        petunjuk = buat_petunjuk(maks, mode, minimal)

    while True:
        teks = input(f"{pesan}{petunjuk} ").strip()
        if teks == "":
            print("Input tidak boleh kosong!")
        elif len(teks) < minimal:
            print(f"Minimal {minimal} karakter!")
        elif len(teks) > maks:
            print(f"Maksimal {maks} karakter!")
        elif mode == "huruf" and not teks.replace(" ", "").isalpha():
            print("Hanya boleh berisi huruf dan spasi!")
        elif mode == "username" and (not teks.isalnum() or len(teks) < 4):
            print("Username minimal 4 karakter, hanya huruf dan angka tanpa spasi!")
        elif mode == "huruf":
            return teks.title()
        elif mode == "username":
            return teks.lower()
        else:
            return teks


def baca_password(pesan):
    """Baca password tanpa menampilkan ketikan (getpass bawaan Python)."""
    return getpass.getpass(pesan)


def input_password(pesan="Password: ", username=""):
    petunjuk = info("minimal 8 karakter", "harus ada huruf", "harus ada angka",
                    "harus ada huruf besar", "tidak boleh ada spasi")
    while True:
        pw = baca_password(f"{pesan}{petunjuk} ")

        # Kumpulkan semua aturan yang dilanggar
        gagal = []
        if len(pw) < 8:
            gagal.append("Minimal 8 karakter")
        if not any(c.isalpha() for c in pw):
            gagal.append("Harus ada huruf")
        if not any(c.isdigit() for c in pw):
            gagal.append("Harus ada angka")
        if not any(c.isupper() for c in pw):
            gagal.append("Harus ada huruf besar")
        if " " in pw:
            gagal.append("Tidak boleh ada spasi")
        if username != "" and pw.lower() == username:
            gagal.append("Tidak boleh sama dengan username")

        if not gagal:
            return pw
        for alasan in gagal:
            print(f"- {alasan}")


def input_kode(pesan, sumber, petunjuk=None):
    """Minta kode (misal P001). Kalau tidak ada di `sumber`, hasilnya None."""
    if petunjuk is None:
        contoh = list(sumber)[0] if sumber else ""
        petunjuk = info("pilih dari tabel", f"contoh: {contoh}")
    kode = input(f"{pesan}{petunjuk} ").strip().upper()
    if kode not in sumber:
        print("Kode tidak ditemukan!")
        return None
    return kode


def tampilkan_menu(nama_menu, opsi):
    """Cetak menu bernomor dan kembalikan nomor yang dipilih (mulai dari 1)."""
    print(baris)
    print(nama_menu)
    for nomor, teks in enumerate(opsi, start=1):
        print(f"[{nomor}].{teks}")
    return input_angka("Pilih menu ", 1, len(opsi))


def pilih_opsi(pesan, daftar):
    """Seperti menu kecil. Kembalikan nomor pilihan (mulai dari 1)."""
    print(pesan)
    for nomor, teks in enumerate(daftar, start=1):
        print(f"  [{nomor}] {teks}")
    return input_angka("Pilihan ", 1, len(daftar))


def konfirmasi(pesan, default=False):
    """Pertanyaan ya/tidak. Enter saja = jawaban default."""
    if default:
        petunjuk = "(Y/n)"
    else:
        petunjuk = "(y/N)"
    while True:
        jawab = input(f"{pesan} {petunjuk}: ").strip().lower()
        if jawab == "":
            return default
        if jawab in ("y", "ya"):
            return True
        if jawab in ("n", "tidak"):
            return False
        print("Jawab dengan y atau n!")


def cek_pemeriksaan(db, kode_pasien, kode_dokter, hari):
    """Kembalikan daftar masalah. Kalau kosong berarti boleh mendaftar."""
    jumlah_aktif = 0          # pemeriksaan belum lunas di dokter & hari yang sama
    pasien_sudah_daftar = False
    for pm in db["pemeriksaan"]:
        if pm["kode_dokter"] == kode_dokter and pm["hari"] == hari and not pm["lunas"]:
            jumlah_aktif += 1
            if pm["kode_pasien"] == kode_pasien:
                pasien_sudah_daftar = True

    masalah = []
    if pasien_sudah_daftar:
        masalah.append("Pasien sudah punya pemeriksaan belum lunas di dokter dan hari ini")
    if jumlah_aktif >= KUOTA_PER_HARI:
        masalah.append(f"Kuota dokter hari ini penuh (maks {KUOTA_PER_HARI})")
    return masalah


def punya_tagihan(db, kode_pasien):
    """True kalau pasien masih punya pemeriksaan yang belum lunas."""
    for pm in db["pemeriksaan"]:
        if pm["kode_pasien"] == kode_pasien and not pm["lunas"]:
            return True
    return False

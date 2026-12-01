import pwinput
import data

KUOTA_MAKS = 5
UANG_MAKS = 100_000_000
SIMBOL_KELUHAN = ",.-/()"  # tanda baca yang boleh dipakai di keluhan


def angka_bulat(teks):
    return teks.isascii() and teks.isdecimal()


# ---------- input berulang sampai valid ----------

def minta_input(pesan, cek, boleh_kosong=False, rahasia=False):
    """Ulangi input sampai lolos fungsi cek. Mengembalikan nilai hasil cek."""
    while True:
        if rahasia:
            nilai = pwinput.pwinput(pesan)
        else:
            nilai = input(pesan).strip()
        if nilai == "" and boleh_kosong:
            return None
        try:
            return cek(nilai)
        except ValueError as e:
            print(f">> {e}")


def minta_kode(pesan, sumber, label, pesan_tidak_ada=None):
    """Minta kode sampai ada di sumber (dictionary). Dikosongkan = batal."""
    kode = minta_input(
        f"{pesan} (kosong = batal): ",
        lambda k: cek_kode(k, sumber, label, pesan_tidak_ada),
        boleh_kosong=True,
    )
    if kode is None:
        raise ValueError("Dibatalkan.")
    return kode


def minta_password(username):
    print("Syarat password: minimal 8 karakter, ada huruf besar, huruf kecil,")
    print("angka, dan simbol (contoh @ # !), tanpa spasi.")
    while True:
        password = minta_input("Password         : ", lambda p: cek_password(p, username), rahasia=True)
        konfirmasi = pwinput.pwinput("Ulangi password   : ")
        try:
            cek_konfirmasi(password, konfirmasi)
            return password
        except ValueError as e:
            print(f">> {e}")


# ---------- aturan per data ----------

def cek_nama(nama):
    nama = " ".join(nama.split())
    if nama == "":
        raise ValueError("Nama tidak boleh kosong.")
    if len(nama) < 3:
        raise ValueError("Nama minimal 3 karakter.")
    if len(nama) > 30:
        raise ValueError("Nama maksimal 30 karakter.")
    if any(c.isdigit() for c in nama):
        raise ValueError("Nama tidak boleh mengandung angka.")
    if not nama.replace(" ", "").isalpha():
        raise ValueError("Nama hanya boleh berisi huruf dan spasi, tanpa simbol.")
    return nama.title()


def cek_umur(umur):
    umur = umur.strip()
    if umur == "":
        raise ValueError("Umur tidak boleh kosong.")
    if not angka_bulat(umur):
        raise ValueError("Umur harus bilangan bulat, tanpa huruf, simbol, atau desimal.")
    umur = int(umur)
    if umur > 120:
        raise ValueError("Umur harus antara 0 sampai 120 tahun.")
    return umur


def cek_keluhan(keluhan):
    keluhan = " ".join(keluhan.split())
    if keluhan == "":
        raise ValueError("Keluhan tidak boleh kosong.")
    if len(keluhan) < 3:
        raise ValueError("Keluhan minimal 3 karakter.")
    if len(keluhan) > 40:
        raise ValueError("Keluhan maksimal 40 karakter.")
    isi = keluhan.replace(" ", "")
    for simbol in SIMBOL_KELUHAN:
        isi = isi.replace(simbol, "")
    if isi == "" or not isi.isalnum():
        raise ValueError("Keluhan hanya boleh berisi huruf, angka, spasi, dan tanda , . - / ( )")
    return keluhan


def cek_username(username):
    username = username.strip().lower()
    if username == "":
        raise ValueError("Username tidak boleh kosong.")
    if " " in username:
        raise ValueError("Username tidak boleh mengandung spasi.")
    if len(username) < 3:
        raise ValueError("Username minimal 3 karakter.")
    if len(username) > 15:
        raise ValueError("Username maksimal 15 karakter.")
    if not (username.isascii() and username.isalnum()):
        raise ValueError("Username hanya boleh berisi huruf dan angka, tanpa simbol.")
    if username == data.admin["username"].lower():
        raise ValueError("Username tidak boleh sama dengan username admin.")
    if any(p["username"].lower() == username for p in data.data_pasien.values()):
        raise ValueError("Username sudah dipakai, silahkan gunakan username lain.")
    return username


def cek_password(password, username=""):
    if password == "":
        raise ValueError("Password tidak boleh kosong.")
    if " " in password:
        raise ValueError("Password tidak boleh mengandung spasi.")
    if len(password) < 8:
        raise ValueError("Password minimal 8 karakter.")
    if not any(c.isupper() for c in password):
        raise ValueError("Password harus memiliki minimal 1 huruf besar.")
    if not any(c.islower() for c in password):
        raise ValueError("Password harus memiliki minimal 1 huruf kecil.")
    if not any(c.isdigit() for c in password):
        raise ValueError("Password harus memiliki minimal 1 angka.")
    if all(c.isalnum() for c in password):
        raise ValueError("Password harus memiliki minimal 1 karakter spesial (contoh: @, #, !).")
    if password.lower() == username.lower():
        raise ValueError("Password tidak boleh sama dengan username.")
    return password


def cek_konfirmasi(password, konfirmasi):
    if password != konfirmasi:
        raise ValueError("Konfirmasi password tidak sama, silahkan ulangi.")


def cek_uang(teks):
    teks = teks.strip()
    if teks == "":
        raise ValueError("Nominal tidak boleh kosong.")
    if not angka_bulat(teks):
        raise ValueError("Nominal harus berupa angka bulat, tanpa huruf atau simbol.")
    uang = int(teks)
    if uang < 1:
        raise ValueError("Nominal minimal Rp1.")
    if uang > UANG_MAKS:
        raise ValueError("Nominal maksimal Rp100.000.000.")
    return uang


def cek_kode(kode, sumber, label, pesan_tidak_ada=None):
    """Kode harus ada di dictionary sumber. Mengembalikan kode (huruf besar)."""
    kode = kode.strip().upper()
    if kode == "":
        raise ValueError(f"{label} tidak boleh kosong.")
    if kode not in sumber:
        raise ValueError(pesan_tidak_ada or f"{label} tidak terdaftar.")
    return kode


def cek_pendaftaran(kode_pasien, kode_dokter, hari):
    """Aturan pendaftaran: dokter praktik di hari itu, tidak ganda, dan kuota per tanggal belum penuh."""
    if kode_pasien not in data.data_pasien:
        raise ValueError("Pasien belum terdaftar.")
    if kode_dokter not in data.data_dokter:
        raise ValueError("Dokter tidak tersedia.")
    if hari not in data.data_dokter[kode_dokter]["hari"]:
        raise ValueError(f"Dokter tidak praktik pada hari {hari}.")

    tanggal = data.tanggal_praktik(hari)
    sama = [
        pm for pm in data.data_pemeriksaan
        if pm["kode_dokter"] == kode_dokter and pm.get("tanggal") == tanggal
    ]
    if any(pm["kode_pasien"] == kode_pasien for pm in sama):
        raise ValueError(f"Pasien sudah terdaftar pada dokter ini tanggal {tanggal}.")
    if len(sama) >= KUOTA_MAKS:
        raise ValueError(f"Kuota dokter pada {hari} ({tanggal}) sudah penuh (maksimal {KUOTA_MAKS} pasien).")

# Login admin, login user, dan registrasi.
from InquirerPy import inquirer

from data import db, simpan_data, buat_kode
from validasi import input_angka, input_teks, input_password
from tampilan import judul

MAKS_PERCOBAAN = 3


def login_admin():
    judul("LOGIN ADMIN")
    for percobaan in range(1, MAKS_PERCOBAAN + 1):
        username = inquirer.text(message="Username: ").execute().strip().lower()
        password = inquirer.secret(message="Password: ").execute()

        if username == db["admin"]["username"] and password == db["admin"]["password"]:
            print("\nLogin admin berhasil!")
            return True

        sisa = MAKS_PERCOBAAN - percobaan
        if sisa > 0:
            print(f"Username/password salah! Sisa percobaan: {sisa}")

    print("\nLogin gagal 3 kali.")
    return False


def login_user():
    """Hasil: kode pasien kalau berhasil, None kalau gagal."""
    judul("LOGIN USER")
    if not db["pasien"]:
        print("Belum ada pasien terdaftar. Silakan registrasi dulu.")
        return None

    for percobaan in range(1, MAKS_PERCOBAAN + 1):
        username = inquirer.text(message="Username: ").execute().strip().lower()
        password = inquirer.secret(message="Password: ").execute()

        for kode, pasien in db["pasien"].items():
            if pasien["username"] == username and pasien["password"] == password:
                print(f"\nLogin berhasil! Selamat datang, {pasien['nama']}.")
                return kode

        sisa = MAKS_PERCOBAAN - percobaan
        if sisa > 0:
            print(f"Username/password salah! Sisa percobaan: {sisa}")

    print("\nLogin gagal 3 kali.")
    return None


def registrasi():
    judul("REGISTRASI")

    nama = input_teks("Nama lengkap : ", maks=30, mode="huruf", minimal=3)
    umur = input_angka("Umur (0-120) : ", 0, 120)
    keluhan = input_teks("Keluhan      : ", maks=40, minimal=3)

    # Username harus unik (tidak boleh sama dengan pasien lain atau admin)
    while True:
        username = input_teks("Username     : ", maks=15, mode="username")
        terpakai = username == db["admin"]["username"]
        for pasien in db["pasien"].values():
            if pasien["username"] == username:
                terpakai = True
        if terpakai:
            print("Username sudah dipakai, coba yang lain!")
        else:
            break

    # Password harus diketik dua kali dengan hasil sama
    while True:
        password = input_password("Password     : ", username)
        if password == inquirer.secret(message="Ulangi password: ").execute():
            break
        print("Password tidak sama, ulangi!")

    kode = buat_kode("P", db["pasien"].keys())
    db["pasien"][kode] = {
        "nama": nama, "umur": umur, "keluhan": keluhan,
        "username": username, "password": password,
    }
    simpan_data(db)
    print(f"\nRegistrasi berhasil! Kode pasien kamu: {kode}")
    return kode


from InquirerPy import inquirer

from data import db, simpan_data, buat_kode
from validasi import input_angka, input_teks, input_password

MAKS_PERCOBAAN = 3
baris = "=" * 60


def judul(teks):
    print(baris)
    print(teks.center(60))
    print(baris)


def login_admin():
    judul("LOGIN ADMIN")
    for sisa in range(MAKS_PERCOBAAN - 1, -1, -1):
        username = inquirer.text(message="Username: ").execute().strip().lower()
        password = inquirer.secret(message="Password: ").execute()
        if username == db["admin"]["username"] and password == db["admin"]["password"]:
            print("\nLogin admin berhasil!")
            return True
        if sisa > 0:
            print(f"Username/password salah! Sisa percobaan: {sisa}")
    print("\nLogin gagal 3 kali.")
    return False


def login_user():
    judul("LOGIN USER")
    if not db["pasien"]:
        print("Belum ada pasien terdaftar. Silakan registrasi dulu.")
        return None
    for sisa in range(MAKS_PERCOBAAN - 1, -1, -1):
        username = inquirer.text(message="Username: ").execute().strip().lower()
        password = inquirer.secret(message="Password: ").execute()
        for kode, pasien in db["pasien"].items():
            if pasien["username"] == username and pasien["password"] == password:
                print(f"\nLogin berhasil! Selamat datang, {pasien['nama']}.")
                return kode
        if sisa > 0:
            print(f"Username/password salah! Sisa percobaan: {sisa}")
    print("\nLogin gagal 3 kali.")
    return None


def registrasi():
    judul("REGISTRASI")
    terpakai = {p["username"] for p in db["pasien"].values()}
    terpakai.add(db["admin"]["username"])

    nama = input_teks("Nama lengkap : ", maks=30, mode="huruf")
    umur = input_angka("Umur (0-120) : ", 0, 120)
    keluhan = input_teks("Keluhan      : ", maks=40)
    while True:
        username = input_teks("Username     : ", maks=15, mode="username")
        if username in terpakai:
            print("Username sudah dipakai, coba yang lain!")
        else:
            break
    while True:
        password = input_password("Password     : ")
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
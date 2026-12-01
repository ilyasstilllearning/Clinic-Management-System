import pwinput
import data
from util import judul, tunggu
from validasi import minta_input, minta_password, cek_nama, cek_umur, cek_keluhan, cek_username

MAKS_PERCOBAAN = 3


def login_admin(nama, sandi):
    nama = nama.strip().lower()
    if nama == "" or sandi == "":
        raise ValueError("Username dan Password tidak boleh kosong!")
    if nama == data.admin["username"].lower() and sandi == data.admin["password"]:
        return True
    raise ValueError("Username atau Password salah!")


def login_user(nama, sandi):
    nama = nama.strip().lower()
    if nama == "" or sandi == "":
        raise ValueError("Username dan Password tidak boleh kosong!")
    # cari pasien yang username dan password-nya cocok
    for kode, p in data.data_pasien.items():
        if p["username"].lower() == nama and p["password"] == sandi:
            return kode
    raise ValueError("Username atau Password salah!")


def masuk(judul_login, cek_login):
    """Minta username & password maksimal 3 kali. Mengembalikan hasil cek_login, atau None jika gagal."""
    judul(judul_login)
    try:
        for sisa in range(MAKS_PERCOBAAN - 1, -1, -1):
            nama = input("Masukkan Username: ")
            sandi = pwinput.pwinput("Masukkan Password: ")
            try:
                return cek_login(nama, sandi)
            except ValueError as e:
                print(f"\n>> {e}")
                if sisa > 0:
                    print(f">> Sisa percobaan: {sisa}\n")
        print(f"\n>> Login gagal {MAKS_PERCOBAAN} kali.")
    except KeyboardInterrupt:
        print("\n\n>> Login dibatalkan.")
    return None


def registrasi():
    judul("REGISTRASI PASIEN")
    try:
        nama = minta_input("Nama lengkap     : ", cek_nama)
        umur = minta_input("Umur (0-120)     : ", cek_umur)
        keluhan = minta_input("Keluhan          : ", cek_keluhan)
        username = minta_input("Username         : ", cek_username)
        password = minta_password(username)

        kode = data.kode_pasien_baru()
        data.data_pasien[kode] = {
            "nama": nama,
            "umur": umur,
            "keluhan": keluhan,
            "username": username,
            "password": password,
        }
        data.simpan()
        print(f"\n>> Registrasi berhasil! Kode pasien: {kode}")
        return kode
    except KeyboardInterrupt:
        print("\n\n>> Registrasi dibatalkan.")
        return None
    finally:
        tunggu("\nTekan Enter untuk melanjutkan...")

# Jalankan program dari file ini:  python main.py
from auth import login_admin, login_user, registrasi
from admin import menu_admin
from user import menu_user
from validasi import tampilkan_menu
from tampilan import bersihkan


def jeda():
    input("\nTekan Enter untuk lanjut...")


def menu_utama():
    bersihkan()
    while True:
        pilihan = tampilkan_menu("Clinic Management System", (
            "Login sebagai admin", "Login sebagai user", "Registrasi", "Exit"))

        if pilihan == 1:
            if login_admin():
                menu_admin()
            else:
                jeda()
        elif pilihan == 2:
            kode_pasien = login_user()
            if kode_pasien is not None:
                menu_user(kode_pasien)
            else:
                jeda()
        elif pilihan == 3:
            registrasi()
            jeda()
        elif pilihan == 4:
            print("Terima kasih telah menggunakan program ini.")
            break


if __name__ == "__main__":
    try:
        menu_utama()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan. Terima kasih.")

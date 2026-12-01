# Jalankan program dari file ini: python main.py
from InquirerPy import inquirer
from InquirerPy.base.control import Choice

from auth import login_admin, login_user, registrasi
from admin import menu_admin
from user import menu_user
from tampilan import baris, bersihkan


def jeda():
    input("\nTekan Enter untuk lanjut...")


def menu_utama():
    bersihkan()
    while True:
        print(baris)
        print("Clinic Management System")

        pilihan = inquirer.select(
            message="Pilihan yang tersedia: ",
            choices=[
                Choice(value=1, name="[1].Login sebagai admin"),
                Choice(value=2, name="[2].Login sebagai user"),
                Choice(value=3, name="[3].Registrasi"),
                Choice(value=4, name="[4].Exit"),
            ]
        ).execute()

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

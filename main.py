from InquirerPy import inquirer
from InquirerPy.base.control import Choice
import os

from auth import login_admin, login_user, registrasi
from admin import menu_admin
from user import menuUser

baris = "=" * 60


def jeda():
    input("\nTekan Enter untuk lanjut...")


def menu_utama():
    os.system('cls')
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
                menuUser(kode_pasien)
            else:
                jeda()
        elif pilihan == 3:
            registrasi()
            jeda()
        elif pilihan == 4:
            print("Terima kasih telah menggunakan program ini.")
            break


if __name__ == "__main__":
    menu_utama()
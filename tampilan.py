
import os
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator

baris = "=" * 60


def bersihkan():
    os.system("cls" if os.name == "nt" else "clear")


def jeda():
    input("\nTekan Enter untuk lanjut...")


def judul(teks):
    print(baris)
    print(teks.center(60))
    print(baris)


def rp(angka):
    return "Rp " + f"{int(angka):,}".replace(",", ".")


def pilih_menu(pesan, daftar):
    pilihan = []
    for item in daftar:
        if item is None:
            pilihan.append(Separator())
        else:
            pilihan.append(Choice(value=item[0], name=item[1]))
    return inquirer.select(message=pesan, choices=pilihan).execute()
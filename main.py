import os
from InquirerPy import inquirer
from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator

baris = "=" * 60
def menu_utama():
    while True:
        print (baris)
        print ("Clinic Management System")

        pilihan = inquirer.select(
            massage= "Pilihan yang tersedia: ",
            choices= [
                Choice(value = 1, name = "[1].Login sebagai admin"),
                Choice(value = 2, name = "[2].Login sebagai user"),
                Choice(value = 3, name = "[3].Registrasi"),feat
                Choice(value = 4, name = "[4].Exit")
            ]
        ).execute()

        if pilihan == 1:
            
        elif pilihan == 2:
            
        elif pilihan == 3:

        elif pilihan == 4:
            exit()
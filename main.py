from InquirerPy.base.control import Choice
from InquirerPy.separator import Separator
from autentikasi import login_admin, login_user, masuk, registrasi
from admin import menu_admin
from user import menu_user
from util import baris, reset, pilih, tunggu


def menu_utama():
    while True:
        reset()
        print(baris)
        print("C L I N I C   M A N A G E".center(60))
        print("Sistem Manajemen Klinik".center(60))
        print(baris)
        pilihan = pilih("PILIHAN MENU: ", [
            Choice(value=1, name="[1] Masuk Sebagai Admin"),
            Choice(value=2, name="[2] Masuk Sebagai Pasien"),
            Choice(value=3, name="[3] Registrasi Akun Baru"),
            Choice(value=4, name="[4] Keluar"),
            Separator(baris),
        ], qmark="", long_instruction="↑↓ pilih  •  Enter konfirmasi")

        if pilihan == 1:
            if masuk("LOGIN ADMIN", login_admin):
                menu_admin()
            else:
                tunggu("\nTekan Enter untuk melanjutkan...")

        elif pilihan == 2:
            kode_pasien = masuk("LOGIN PASIEN", login_user)
            if kode_pasien:
                menu_user(kode_pasien)
            else:
                tunggu("\nTekan Enter untuk melanjutkan...")

        elif pilihan == 3:
            registrasi()

        else:  # 4 atau Ctrl+C
            print("Terima kasih telah menggunakan program ini.")
            return


if __name__ == "__main__":
    try:
        menu_utama()
    except KeyboardInterrupt:
        print("\n\nProgram dihentikan.")

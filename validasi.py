from InquirerPy import inquirer


def input_angka(pesan, minimum, maksimum):
    while True:
        try:
            nilai = int(inquirer.text(message=pesan).execute().strip())
            if nilai < minimum or nilai > maksimum:
                print(f"Angka harus antara {minimum} sampai {maksimum}!")
            else:
                return nilai
        except ValueError:
            print("Input harus berupa angka bulat!")


def input_teks(pesan, maks=30, mode=None):
    while True:
        teks = inquirer.text(message=pesan).execute().strip()
        if teks == "":
            print("Input tidak boleh kosong!")
        elif len(teks) > maks:
            print(f"Maksimal {maks} karakter!")
        elif mode == "huruf" and not teks.replace(" ", "").isalpha():
            print("Hanya boleh berisi huruf dan spasi!")
        elif mode == "username" and (not teks.isalnum() or len(teks) < 4):
            print("Username minimal 4 karakter, hanya huruf dan angka tanpa spasi!")
        else:
            if mode == "huruf":
                return teks.title()
            if mode == "username":
                return teks.lower()
            return teks


def input_password(pesan="Password: "):
    while True:
        pw = inquirer.secret(message=pesan).execute()
        if len(pw) < 4:
            print("Password minimal 4 karakter!")
        else:
            return pw

def input_uang(pesan):
    """Nominal uang lebih dari 0."""
    while True:
        try:
            nilai = float(inquirer.text(message=pesan).execute().strip())
            if nilai <= 0:
                print("Nominal harus lebih dari 0!")
            else:
                return nilai
        except ValueError:
            print("Input harus berupa angka!")


def input_kode(pesan, sumber):
    """Kode harus ada di dictionary 'sumber'. Mengembalikan None jika tidak ada."""
    kode = inquirer.text(message=pesan).execute().strip().upper()
    if kode not in sumber:
        print("Kode tidak ditemukan!")
        return None
    return kode
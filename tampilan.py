# Fungsi kecil untuk tampilan yang dipakai banyak file.
import os
from rich.console import Console

baris = "=" * 60
console = Console()


def bersihkan():
    """Bersihkan layar terminal (Windows: cls, Linux/Mac: clear)."""
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def judul(teks):
    print(baris)
    print(teks.center(60))
    print(baris)


def rp(angka):
    """Ubah 50000 menjadi 'Rp 50.000'."""
    return "Rp " + f"{angka:,}".replace(",", ".")

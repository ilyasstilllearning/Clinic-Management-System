import os
from InquirerPy import inquirer
from rich.console import Console
from rich.table import Table

baris = "=" * 60
console = Console()


def reset():
    os.system("cls" if os.name == "nt" else "clear")


def judul(teks):
    reset()
    print(baris)
    print(teks.center(60))
    print(baris)


def table(title_text):
    return Table(title=title_text, show_lines=True)


def rupiah(nilai):
    return f"Rp {int(nilai):,}".replace(",", ".")


def tunggu(pesan="\nTekan Enter untuk kembali..."):
    """Jeda sampai Enter. Ctrl+C di sini diabaikan supaya program tidak crash."""
    try:
        input(pesan)
    except (KeyboardInterrupt, EOFError):
        pass


def pilih(pesan, pilihan, **opsi):
    """Menu pilihan panah. Mengembalikan None jika dibatalkan dengan Ctrl+C."""
    try:
        return inquirer.select(message=pesan, choices=pilihan, **opsi).execute()
    except KeyboardInterrupt:
        return None

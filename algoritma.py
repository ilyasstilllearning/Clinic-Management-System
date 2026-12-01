"""Algoritma searching dan sorting buatan sendiri (tanpa sorted/.sort bawaan)."""


def cari_linear(daftar, cocok):
    """Linear search: telusuri satu per satu, simpan item yang lolos fungsi cocok."""
    hasil = []
    for item in daftar:
        if cocok(item):
            hasil.append(item)
    return hasil


def urutkan(daftar, kunci, terbalik=False):
    """Insertion sort (stabil). kunci = fungsi pengambil nilai pembanding."""
    hasil = list(daftar)
    for i in range(1, len(hasil)):
        sisip = hasil[i]
        nilai = kunci(sisip)
        j = i - 1
        # geser elemen yang posisinya salah ke kanan
        while j >= 0 and ((kunci(hasil[j]) < nilai) if terbalik else (kunci(hasil[j]) > nilai)):
            hasil[j + 1] = hasil[j]
            j -= 1
        hasil[j + 1] = sisip
    return hasil

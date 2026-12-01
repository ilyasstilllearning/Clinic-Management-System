from data import data_pemeriksaan, simpan
from kelola_pemeriksaan import tabel_pemeriksaan
from util import judul, rupiah, tunggu
from validasi import minta_input, minta_kode, cek_uang


def proses_bayar(pm):
    print(f"\nTotal tagihan : {rupiah(pm['total'])}")
    uang = minta_input("Uang bayar    : ", cek_uang)
    if uang < pm["total"]:
        raise ValueError(f"Uang kurang {rupiah(pm['total'] - uang)}. Status tetap BELUM LUNAS.")

    pm["lunas"] = True
    simpan()
    print(f"\n>> Pembayaran berhasil! Kembalian: {rupiah(uang - pm['total'])}")


def bayar_pemeriksaan():
    judul("PEMBAYARAN")
    try:
        # hanya tagihan yang belum lunas, dengan kunci ID agar mudah dicari
        belum = {pm["id"]: pm for pm in data_pemeriksaan if not pm["lunas"]}
        if not belum:
            raise ValueError("Tidak ada tagihan yang belum lunas.")

        tabel_pemeriksaan(belum.values())
        id_pm = minta_kode(
            "\nID pemeriksaan yang dibayar", belum, "ID pemeriksaan",
            "ID pemeriksaan tidak ditemukan atau sudah lunas!"
        )
        proses_bayar(belum[id_pm])
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()

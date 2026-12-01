from data import data_pasien, data_dokter, data_pemeriksaan, hitung_diskon, tambah_pemeriksaan, tanggal_praktik
from kelola_dokter import tabel_dokter
from kelola_pemeriksaan import tabel_pemeriksaan, rincian_pemeriksaan
from kelola_pembayaran import proses_bayar
from util import judul, console, rupiah, tunggu, pilih
from validasi import minta_kode, cek_pendaftaran


def daftar_periksa(kode_pasien):
    judul("DAFTAR PERIKSA")
    try:
        pasien = data_pasien[kode_pasien]

        tabel_dokter()
        kode_dokter = minta_kode("\nKode dokter", data_dokter, "Kode dokter")
        dokter = data_dokter[kode_dokter]

        hari = pilih("Pilih hari praktik: ", list(dokter["hari"]))
        if hari is None:
            raise ValueError("Dibatalkan.")
        cek_pendaftaran(kode_pasien, kode_dokter, hari)

        total = hitung_diskon(pasien["umur"], dokter["tarif"])[1]
        yakin = input(
            f"\nDaftar ke {dokter['nama']} hari {hari} ({tanggal_praktik(hari)}) "
            f"dengan total {rupiah(total)}? (y/n): "
        ).strip().lower()
        if yakin != "y":
            print("\n>> Pendaftaran dibatalkan.")
            return

        pm = tambah_pemeriksaan(kode_pasien, kode_dokter, hari)
        print(f"\n>> Pendaftaran berhasil! ID pemeriksaan kamu: {pm['id']}")
        rincian_pemeriksaan(pm)
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()


def riwayat_pembayaran(kode_pasien):
    judul("RIWAYAT & PEMBAYARAN")
    try:
        riwayat = [pm for pm in data_pemeriksaan if pm["kode_pasien"] == kode_pasien]
        if not riwayat:
            raise ValueError("Kamu belum punya riwayat pemeriksaan.")

        tabel_pemeriksaan(riwayat)

        belum = {pm["id"]: pm for pm in riwayat if not pm["lunas"]}
        if not belum:
            console.print("\n>> Semua tagihan kamu sudah lunas.")
            return

        mau_bayar = input("\nMau bayar tagihan sekarang? (y/n): ").strip().lower()
        if mau_bayar != "y":
            return

        id_pm = minta_kode(
            "ID pemeriksaan yang dibayar", belum, "ID pemeriksaan",
            "ID pemeriksaan tidak ditemukan atau sudah lunas!"
        )
        proses_bayar(belum[id_pm])
    except ValueError as e:
        print(f"\n>> {e}")
    except KeyboardInterrupt:
        print("\n\n>> Input dibatalkan.")
    finally:
        tunggu()

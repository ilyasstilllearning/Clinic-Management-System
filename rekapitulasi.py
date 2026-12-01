from collections import Counter
from data import data_pasien, data_dokter, data_pemeriksaan
from util import judul, console, tunggu, table as table_util, rupiah


def rekapitulasi():
    judul("REKAPITULASI KLINIK")
    try:
        lunas = [pm for pm in data_pemeriksaan if pm["lunas"]]
        belum = [pm for pm in data_pemeriksaan if not pm["lunas"]]
        pendapatan = sum(pm["total"] for pm in lunas)
        tagihan = sum(pm["total"] for pm in belum)
        # float: rata-rata total per pemeriksaan
        rata = sum(pm["total"] for pm in data_pemeriksaan) / len(data_pemeriksaan) if data_pemeriksaan else 0.0
        spesialis = sorted({d["spesialis"] for d in data_dokter.values()})

        tabel = table_util("Rekap Klinik")
        tabel.add_column("Keterangan")
        tabel.add_column("Nilai", justify="right")
        tabel.add_row("Total pasien terdaftar", str(len(data_pasien)))
        tabel.add_row("Total pemeriksaan", str(len(data_pemeriksaan)))
        tabel.add_row("Lunas", str(len(lunas)))
        tabel.add_row("Belum lunas", str(len(belum)))
        tabel.add_row("Total pendapatan (lunas)", rupiah(pendapatan))
        tabel.add_row("Tagihan belum dibayar", rupiah(tagihan))
        tabel.add_row("Rata-rata biaya per pemeriksaan", rupiah(rata))
        tabel.add_row("Spesialisasi tersedia", ", ".join(spesialis))

        # hitung jumlah pemeriksaan tiap dokter
        hitung = Counter(data_dokter[pm["kode_dokter"]]["nama"] for pm in data_pemeriksaan)
        tabel_per_dokter = table_util("Pemeriksaan Per Dokter")
        tabel_per_dokter.add_column("Dokter")
        tabel_per_dokter.add_column("Jumlah", justify="center")
        for d in data_dokter.values():
            tabel_per_dokter.add_row(d["nama"], str(hitung[d["nama"]]))

        console.print(tabel)
        console.print("")
        console.print(tabel_per_dokter)
    except KeyError as e:
        console.print(f"\n>> Data tidak lengkap, kolom {e} tidak ditemukan.")
    except Exception as e:
        console.print(f"\n>> Terjadi kesalahan: {e}")
    finally:
        tunggu()

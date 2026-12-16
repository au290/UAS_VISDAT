"""Menghitung empat KPI dashboard Penjualan Starpets dari 2310817210014_data.csv.

Cara pakai: python 2310817210014_kpi.py [path_csv]
Tanpa argumen, script membaca 2310817210014_data.csv di folder yang sama.
"""
import csv
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

BULAN = ["", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
CSV_PATH = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("2310817210014_data.csv")


def baca_data(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            # createdAt tercatat dalam UTC, diubah ke WITA (UTC+8)
            waktu = datetime.fromisoformat(r["createdAt"].replace("Z", "+00:00")) + timedelta(hours=8)
            rows.append({
                "sukses": r["status"] == "1",
                "pet": r["name"],
                # sellerPrice memakai koma sebagai pemisah desimal
                "harga": float(r["sellerPrice"].replace(".", "").replace(",", ".")),
                "tanggal": waktu.date(),
                "jam": waktu.hour,
            })
    return rows


def rupiah_style(x, desimal=2):
    # format angka gaya Indonesia: titik ribuan, koma desimal
    return f"{x:,.{desimal}f}".replace(",", "X").replace(".", ",").replace("X", ".")


def main():
    data = baca_data(CSV_PATH)
    total = len(data)
    sukses = [d for d in data if d["sukses"]]
    gagal = [d for d in data if not d["sukses"]]

    # KPI 1: pendapatan masuk = jumlah harga transaksi sukses
    pendapatan = sum(d["harga"] for d in sukses)
    hilang = sum(d["harga"] for d in gagal)

    # KPI 2: tingkat sukses
    tingkat_sukses = len(sukses) / total * 100

    # KPI 3: pet terlaris = pet dengan jumlah transaksi terbanyak
    pet, jumlah_pet = Counter(d["pet"] for d in data).most_common(1)[0]
    pendapatan_pet = sum(d["harga"] for d in sukses if d["pet"] == pet)

    # KPI 4: jam teramai = jendela 3 jam dengan penjualan terbanyak,
    # hanya hari dengan data penuh (hari pertama dan terakhir dibuang)
    hari = sorted({d["tanggal"] for d in data})
    hari_penuh = set(hari[1:-1])
    per_jam = Counter(d["jam"] for d in data if d["tanggal"] in hari_penuh)
    total_jam = sum(per_jam.values())
    mulai = max(range(24), key=lambda h: (sum(per_jam[(h + i) % 24] for i in range(3)), -h))
    jendela = sum(per_jam[(mulai + i) % 24] for i in range(3))

    print(f"Data: {total} transaksi, {hari[0].day}-{hari[-1].day} {BULAN[hari[-1].month]} {hari[-1].year} (WITA)")
    print()
    print(f"Pendapatan masuk   : USD {rupiah_style(pendapatan)} dari {len(sukses)} transaksi sukses"
          f" (USD {rupiah_style(hilang)} hilang karena transaksi gagal)")
    print(f"Tingkat sukses     : {rupiah_style(tingkat_sukses, 1)}% ({len(gagal)} gagal dari {total} transaksi)")
    print(f"Pet terlaris       : {pet}, {jumlah_pet} transaksi ({rupiah_style(jumlah_pet / total * 100, 1)}% penjualan,"
          f" {rupiah_style(pendapatan_pet / pendapatan * 100, 1)}% pendapatan)")
    print(f"Jam teramai (WITA) : {mulai:02d}.00-{(mulai + 2) % 24:02d}.59, {rupiah_style(jendela / total_jam * 100, 1)}% penjualan"
          f" pada {min(hari_penuh).day}-{max(hari_penuh).day} {BULAN[max(hari_penuh).month]}"
          f" ({rupiah_style(jendela / total_jam * 100 / 12.5, 1)} kali sebaran merata)")


if __name__ == "__main__":
    main()

# Analisis Penjualan Ingame Item Berdasarkan Harga, Kelangkaan, Tipe Pet, dan Status Transaksi

Proyek Ujian Akhir Semester mata kuliah Visualisasi Data, Universitas Lambung Mangkurat, 2026\.

**Damarjati Suryo Laksono** · NIM 2310817210014

## Problem

Penulis menjual pet Roblox di marketplace Starpets melalui 8 akun penjual. Penjualannya ramai, tetapi belum jelas apakah volume itu sebanding dengan pendapatan. Persaingan harga di Starpets berbentuk undercut, yaitu memasang harga sedikit di bawah penawaran terendah, sehingga harga cenderung terus turun. Selain itu, 118 dari 1.000 transaksi (11,8%) gagal.

Proyek ini menjawab satu pertanyaan utama: penjualan ini laris, tapi untung atau buntung? Pertanyaan itu dipecah menjadi lima pertanyaan analitik tentang pet terlaris, hubungan rarity dengan harga, tipe pet, transaksi gagal, dan jam ramai.

## Dataset

Data berisi 1.000 transaksi milik penulis pada 4–9 Oktober 2026 (WITA), dengan 10 atribut.

| Atribut | Keterangan |
| :---- | :---- |
| `id` | ID unik listing |
| `status` | 1 \= sukses, 2 \= gagal |
| `productId` | ID produk |
| `name` | Nama pet (21 nama) |
| `rare` | Tingkat kelangkaan: common, rare, ultra\_rare, legendary |
| `pumping` | Tipe pet: default (Normal), neon, mega\_neon |
| `linkedRobloxAccount_name` | Akun Roblox penjual (8 akun) |
| `sellerPrice` | Harga jual (USD) |
| `sellerCurrency` | Mata uang |
| `createdAt` | Waktu item terjual (UTC) |

Pengolahan data:

- `sellerPrice` memakai koma sebagai desimal, lalu diubah menjadi angka.  
- `createdAt` tercatat dalam UTC, lalu diubah ke WITA (UTC+8).  
- Tidak ada nilai kosong dan setiap `id` unik.  
- Data 4 Oktober baru dimulai pukul 22.34 WITA dan data 9 Oktober tidak penuh, sehingga analisis jam ramai memakai 5–8 Oktober.

## Tools

| Tools | Peruntukan |
| :---- | :---- |
| Google Spreadsheet | Menyimpan data mentah |
| Python | Normalisasi kolom `createdAt` dan `sellerPrice` serta perhitungan statistik |
| HTML, CSS, dan JavaScript | Pembuatan dashboard interaktif |
| Claude Design | Perancangan poster A3 |
| Microsoft Word | Penulisan laporan |

## Dashboard

![Tampilan dashboard](2310817210014_screenshot.png)

Dashboard memuat 4 KPI, 6 panel grafik, filter tanggal, status, rarity, tipe pet, dan akun, serta daftar transaksi yang bisa dicari dan diurutkan. Batang dan irisan donat bisa diklik untuk menyaring data.

### Cara membuka

Buka link dashboard di atas. Dashboard otomatis membaca `2310817210014_data.csv` dari folder yang sama.

Jika `2310817210014_dashboard.html` dibuka langsung dari folder di laptop, browser tidak mengizinkan halaman membaca file CSV secara otomatis. Klik **Pilih file CSV**, lalu pilih `2310817210014_data.csv`. Data hanya dibaca di browser dan disimpan di penyimpanan lokal browser, sehingga saat dibuka lagi dashboard langsung tampil.

### Menghitung ulang KPI

Script `2310817210014_kpi.py` hanya memakai pustaka bawaan Python. Jalankan dari folder repo:

```
python 2310817210014_kpi.py
```

Hasilnya sama dengan kartu KPI di dashboard: pendapatan masuk USD 466,98, tingkat sukses 88,2%, pet terlaris Pain au Chat (406 transaksi), dan jam teramai 00.00–02.59 WITA (26,5% penjualan pada 5–8 Oktober).

## Key Insights

Lima temuan ini sama dengan isi poster A3 dan slide presentasi.

| RQ | Pertanyaan | Insight |
| :---- | :---- | :---- |
| 1 | Pet apa yang paling laku? | Pain au Chat mengisi 40,6% penjualan, tetapi hanya 12,8% pendapatan. |
| 2 | Apakah rarity pet berkorelasi dengan harga? | Median harga Ultra Rare (USD 0,19) 34,5% lebih murah dari Rare (USD 0,29). Korelasi Spearman rarity dengan harga hanya 0,19. |
| 3 | Tipe pet mana yang paling banyak terjual? | Normal mengisi 57,9% penjualan. Mega Neon mengisi 33,4% penjualan dan paling sering gagal (16,5%). |
| 4 | Berapa transaksi gagal, dan kapan? | 118 dari 1.000 transaksi gagal (11,8%), dan 55,1% di antaranya berasal dari satu akun. Tingkat gagal tertinggi pada 4 Oktober (23,6%) dan turun ke 1,7% pada 8 Oktober. |
| 5 | Kapan waktu paling ramai? | Pada 5–8 Oktober, 26,5% penjualan terjadi pukul 00.00–02.59 WITA, 2,1 kali porsi jika penjualan tersebar merata (12,5%). |

## Recommendation

| RQ | Dampak | Rekomendasi |
| :---- | :---- | :---- |
| 1 | Volume tinggi tidak menjamin pendapatan. Lima pet terlaris mengisi 77,1% penjualan, tetapi hanya 45,5% pendapatan. | Pertahankan Pain au Chat untuk perputaran cepat, lalu kejar pendapatan lewat pet bernilai tinggi seperti Strawberry Tortle. |
| 2 | Harga yang dipatok dari rarity saja bisa meleset. | Tetapkan harga dari kombinasi nama pet, rarity, dan tipe pet. |
| 3 | Mega Neon hanya menyumbang 27,4% pendapatan dan paling sering gagal. | Kurangi stok Mega Neon murah dan perbanyak Neon seperti Chihuahua. |
| 4 | Potensi pendapatan yang hilang karena transaksi gagal mencapai USD 38,50 (7,6%). | Bagi pesanan besar ke beberapa akun, dan susun target pendapatan dengan menyisihkan sekitar 7–8% untuk transaksi gagal. |
| 5 | Puncak penjualan jatuh pada siang hari di Amerika Serikat. | Siapkan stok dan harga sebelum pukul 23.00 WITA. |

## Keterbatasan

Data hanya mencakup enam hari, sehingga pola jam ramai dan tingkat gagal perlu diuji ulang dengan periode yang lebih panjang.

## Isi Repository

| File | Isi |
| :---- | :---- |
| `2310817210014_dashboard.html` | Dashboard interaktif (HTML, CSS, dan JavaScript) |
| `2310817210014_data.csv` | Dataset 1.000 transaksi, 10 atribut |
| `2310817210014_ppt.pptx` | Slide presentasi, 10 slide |
| `2310817210014_poster.png` | Poster A3 "Jualan Item ROBLOX: Laris, tapi Untung atau Buntung?" |
| `2310817210014_dashboard.png` | Gambar tampilan dashboard dengan seluruh data |
| `2310817210014_kpi.py` | Script Python untuk menghitung ulang empat KPI dashboard |

&nbsp;

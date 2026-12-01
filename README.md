# Sales Performance & Distribution Excellence – PT Semen Padang

Dashboard interaktif untuk posisi **Corsales Analyst & Excellence**: memantau pencapaian target volume, kinerja per wilayah, segmen proyek, klien korporat, dan ketepatan pengiriman semen.

**Demo langsung:** https://semen-padang-sales-dashboard.vercel.app/

> Data yang dipakai adalah **data simulasi** (`data/MOCK_DATA.csv`), bukan data resmi PT Semen Padang. Proyek ini dibuat sebagai studi kasus portofolio.

![Preview dashboard](docs/preview.png)

## Pertanyaan bisnis
1. Wilayah dan segmen proyek mana yang paling jauh dari target volume?
2. Klien korporat mana yang paling bernilai, dan mana yang paling sering mengalami keterlambatan pengiriman?
3. Bagaimana tren target vs realisasi per bulan, dan kapan kinerja melemah?
4. Di mana tim Corsales sebaiknya memusatkan tindak lanjut?

## Data
| Item | Detail |
|---|---|
| Sumber | `data/MOCK_DATA.csv` (simulasi) |
| Jumlah baris | 1.000 transaksi, Des 2025 – Nov 2026 |
| Dimensi | Wilayah (7), klien korporat (8), segmen proyek (7), jenis produk (4), kemasan (3) |
| Ukuran | Target volume, realisasi volume (ton), harga per ton (Rp), status pengiriman |
| Kualitas | Tidak ada nilai kosong dan tidak ada ID ganda |

## Definisi metrik
- **Attainment** = total realisasi volume ÷ total target volume
- **Estimasi revenue** = Σ (realisasi volume × harga per ton)
- **Ketepatan pengiriman** = 1 − (jumlah pengiriman terlambat ÷ jumlah transaksi)
- Angka agregat dihitung dari total (bukan rata-rata persentase per baris), sehingga attainment tidak bias oleh transaksi kecil.

## Temuan utama (seluruh periode)
- Realisasi **3,38 juta ton** dari target 3,46 juta ton (**97,8%**), estimasi revenue **± Rp 4,1 triliun**.
- Ketepatan pengiriman hanya **77,2%** (228 dari 1.000 pengiriman terlambat), jadi masalah operasional terbesar.
- Attainment terendah di **Riau (96,7%)**, tertinggi di **Bengkulu (99,5%)**.
- Segmen **Kawasan Industri** memiliki kekurangan volume terbesar (± 15 ribu ton di bawah target).
- **PT Jaya Konstruksi** memiliki tingkat keterlambatan tertinggi (28,2%).

## Rekomendasi
1. Tinjau ulang target dan kesiapan stok di wilayah dengan attainment terendah.
2. Tugaskan key account khusus untuk segmen Kawasan Industri.
3. Susun SLA pengiriman dan jadwal armada bersama klien dengan keterlambatan tertinggi.
4. Pantau ketepatan pengiriman sebagai KPI bulanan, bukan hanya volume.

> Selisih antarwilayah dan antarbulan cukup tipis karena data bersifat simulasi. Pada data nyata, uji signifikansi sebelum mengambil keputusan.

## Cara menjalankan
```bash
git clone https://github.com/USERNAME/semen-padang-sales-dashboard.git
cd semen-padang-sales-dashboard
python build.py        # opsional: membangun ulang index.html dari CSV
# buka index.html di browser
```

## Struktur repo
```
├── index.html          # dashboard (hasil build, siap deploy)
├── build.py            # CSV + template → index.html
├── src/template.html   # kode dashboard (HTML/CSS/JS, tanpa library)
├── data/MOCK_DATA.csv  # dataset
└── docs/preview.png    # tangkapan layar untuk README
```

## Teknologi
HTML, CSS, JavaScript murni (grafik SVG), Python 3 (build). Tanpa library eksternal selain Google Fonts.

## Pengembangan berikutnya
- Versi Power BI (model bintang + ukuran DAX)
- Analisis penyebab keterlambatan (kemasan, produk, wilayah)
- Uji signifikansi pada selisih attainment antarwilayah

## Penulis
Rafi Sasputra · [Portofolio]((https://rafisasputra-portfolio.vercel.app/)) · [LinkedIn](https://www.linkedin.com/in/rafi-sasputra-a448b8322/)

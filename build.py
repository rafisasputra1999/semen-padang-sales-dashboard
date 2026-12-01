"""Membangun index.html dari data/MOCK_DATA.csv + src/template.html.
Jalankan: python build.py   (hanya butuh Python 3, tanpa library tambahan)
"""

import csv
import json
from datetime import datetime

MON = [
    "Jan",
    "Feb",
    "Mar",
    "Apr",
    "Mei",
    "Jun",
    "Jul",
    "Agu",
    "Sep",
    "Okt",
    "Nov",
    "Des",
]
COLS = {
    "reg": "Wilayah_Pemasaran",
    "cli": "Nama_Klien_Korporat",
    "seg": "Segmen_Proyek",
    "prod": "Jenis_Produk",
    "pack": "Kemasan",
}

with open("data/MOCK_DATA.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["_d"] = datetime.strptime(r["Tanggal"], "%m/%d/%Y")

start = min(r["_d"] for r in rows)


def midx(d):
    return (d.year - start.year) * 12 + d.month - start.month


n_mon = max(midx(r["_d"]) for r in rows) + 1
D = {k: sorted({r[c] for r in rows}) for k, c in COLS.items()}
D["mon"] = [
    f"{MON[(start.month - 1 + i) % 12]} {str(start.year + (start.month - 1 + i) // 12)[2:]}"
    for i in range(n_mon)
]
ix = {k: {v: i for i, v in enumerate(D[k])} for k in COLS}
D["rows"] = [
    [
        midx(r["_d"]),
        ix["reg"][r[COLS["reg"]]],
        ix["cli"][r[COLS["cli"]]],
        ix["seg"][r[COLS["seg"]]],
        ix["prod"][r[COLS["prod"]]],
        ix["pack"][r[COLS["pack"]]],
        int(r["Target_Volume_Ton"]),
        int(r["Realisasi_Volume_Ton"]),
        int(r["Harga_Per_Ton_Rp"]),
        int(r["Status_Pengiriman"] == "Terlambat"),
    ]
    for r in rows
]

with open("src/template.html", encoding="utf-8") as f:
    tpl = f.read()
html = tpl.replace(
    "__DATA__", json.dumps(D, separators=(",", ":"), ensure_ascii=False)
)
with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)
print(f"index.html dibangun: {len(rows)} transaksi, {n_mon} bulan")

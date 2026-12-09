import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca dataset hasil pemeriksaan manual
file_excel = PROJECT_DIR / "manual_review_v3.xlsx"
if not file_excel.exists():
    raise FileNotFoundError(
        f"File tidak ditemukan: {file_excel}. Letakkan manual_review_v3.xlsx "
        "sejajar dengan file cek_manual_final.py."
    )

try:
    df = pd.read_excel(file_excel, engine="openpyxl")
except ImportError as exc:
    raise SystemExit(
        "Library openpyxl belum terpasang. Jalankan: "
        "python -m pip install openpyxl"
    ) from exc
print("=" * 55)
print("PEMERIKSAAN FINAL DATASET")
print("=" * 55)

# 1. Jumlah data
print("\n1. JUMLAH DATA")
print("Total lowongan:", len(df))

# 2. Nama kolom
print("\n2. NAMA KOLOM")
print(df.columns.tolist())

# 3. Memeriksa kolom penting
kolom_wajib = [
    "keputusan_manual",
    "alasan",
    "position",
    "company"
]

print("\n3. PEMERIKSAAN KOLOM")
for kolom in kolom_wajib:
    if kolom in df.columns:
        print(f"{kolom}: Tersedia")
    else:
        print(f"{kolom}: TIDAK DITEMUKAN")

# 4. Jumlah keputusan manual
print("\n4. HASIL KEPUTUSAN MANUAL")
if "keputusan_manual" in df.columns:
    print(df["keputusan_manual"].value_counts(dropna=False))

# 5. Pemeriksaan data kosong
print("\n5. DATA KOSONG")
print(df.isnull().sum())

# 6. Pemeriksaan alasan
print("\n6. PEMERIKSAAN ALASAN")
if "alasan" in df.columns:
    alasan_kosong = df["alasan"].isna().sum()
    print("Alasan kosong:", alasan_kosong)

# 7. Pemeriksaan ID duplikat
print("\n7. PEMERIKSAAN DUPLIKAT")
if "job_id" in df.columns:
    print("ID duplikat:", df["job_id"].duplicated().sum())

print("\n" + "=" * 55)
print("PEMERIKSAAN DATASET SELESAI")
print("=" * 55)

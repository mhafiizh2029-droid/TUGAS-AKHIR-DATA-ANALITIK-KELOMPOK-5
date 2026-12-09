
import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca dataset hasil scraping
df = pd.read_csv("data/raw_data.csv")

print("=" * 50)
print("LAPORAN PEMERIKSAAN DATASET")
print("=" * 50)

# 1. Ukuran dataset
print("\n1. UKURAN DATASET")
print("Jumlah baris :", len(df))
print("Jumlah kolom :", len(df.columns))

# 2. Nama kolom
print("\n2. NAMA KOLOM")
print(df.columns.tolist())

# 3. Pemeriksaan data kosong
print("\n3. DATA KOSONG")
missing = df.isnull().sum()
print(missing[missing > 0])

# 4. Pemeriksaan duplikasi
print("\n4. DATA DUPLIKAT")
print("Jumlah baris duplikat:", df.duplicated().sum())

if "job_id" in df.columns:
    print("Jumlah ID pekerjaan duplikat:",
          df["job_id"].duplicated().sum())

# 5. Pemeriksaan kategori pekerjaan
print("\n5. STATUS KATEGORI TI")
if "is_it_related" in df.columns:
    print(df["is_it_related"].value_counts(dropna=False))

# 6. Contoh posisi pekerjaan
print("\n6. CONTOH 15 POSISI PEKERJAAN")
if "position" in df.columns:
    print(df["position"].head(15).to_string(index=False))

# 7. Pemeriksaan informasi gaji
print("\n7. INFORMASI GAJI")
if "salary_min" in df.columns and "salary_max" in df.columns:
    print("Gaji minimum tersedia:",
          df["salary_min"].notna().sum())
    print("Gaji maksimum tersedia:",
          df["salary_max"].notna().sum())

# 8. Pemeriksaan URL lowongan
print("\n8. URL LOWONGAN")
if "job_url" in df.columns:
    print("URL tersedia:", df["job_url"].notna().sum())
    print("URL kosong:", df["job_url"].isna().sum())

print("\n" + "=" * 50)
print("PEMERIKSAAN DATASET SELESAI")
print("=" * 50)

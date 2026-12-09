import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca hasil audit versi 3
df = pd.read_csv("data/audit_relevansi_v3.csv")

# Mengambil lowongan yang perlu ditinjau
review = df[
    df["audit_relevansi_v3"] == "Perlu Ditinjau"
]

# Menampilkan informasi penting
print("=" * 60)
print("DAFTAR LOWONGAN YANG PERLU DITINJAU")
print("=" * 60)

for i, row in enumerate(review.itertuples(), 1):
    print(f"\n{i}. {row.position}")
    print(f"   Perusahaan : {row.company}")
    print(f"   Lokasi     : {row.location}")
    print(f"   Deskripsi  : {str(row.description)[:300]}")

# Menyimpan hasil pemeriksaan
review.to_csv(
    "data/manual_review_v3.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nTotal perlu ditinjau:", len(review))
print("File tersimpan: data/manual_review_v3.csv")

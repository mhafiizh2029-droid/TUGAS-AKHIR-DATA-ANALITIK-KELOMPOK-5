
import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca hasil audit
df = pd.read_csv("data/audit_posisi.csv")

# Mengambil pekerjaan yang perlu ditinjau
review = df[df["audit_relevansi"] == "Perlu Ditinjau"]

print("=" * 50)
print("DAFTAR LOWONGAN YANG PERLU DITINJAU")
print("=" * 50)

for i, row in enumerate(review.itertuples(), start=1):
    print(f"\n{i}. {row.position}")
    print(f"   Perusahaan : {row.company}")
    print(f"   Lokasi     : {row.location}")
    print(f"   URL        : {row.job_url}")

print("\nTotal pekerjaan yang perlu ditinjau:", len(review))

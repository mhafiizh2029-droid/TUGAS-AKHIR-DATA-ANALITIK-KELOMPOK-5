
import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca dataset
df = pd.read_csv("data/raw_data.csv")

# Kata kunci pekerjaan TI yang jelas
it_keywords = [
    "software developer", "software engineer",
    "backend", "frontend", "full stack",
    "programmer", "web developer",
    "data scientist", "data analyst",
    "data engineer", "machine learning",
    "artificial intelligence", "ai engineer",
    "cybersecurity", "security engineer",
    "devops", "cloud engineer",
    "network engineer", "database",
    "system administrator", "systems administrator",
    "it support", "qa engineer",
    "quality assurance", "test engineer",
    "mobile developer", "android developer",
    "ios developer", "ui designer", "ux designer"
]

# Kata kunci yang perlu diperiksa secara manual
review_keywords = [
    "technical", "technology", "product manager",
    "engineer", "architect", "analyst",
    "consultant", "research"
]

def classify(position):
    title = str(position).lower()

    if any(word in title for word in it_keywords):
        return "Relevan TI"

    if any(word in title for word in review_keywords):
        return "Perlu Ditinjau"

    return "Tidak Relevan"

# Klasifikasi berdasarkan judul pekerjaan
df["audit_relevansi"] = df["position"].apply(classify)

# Ringkasan hasil
print("HASIL AUDIT RELEVANSI PEKERJAAN")
print("=" * 40)
print(df["audit_relevansi"].value_counts())

# Simpan hasil audit
hasil = df[
    ["position", "company", "location",
     "audit_relevansi", "job_url"]
]

hasil.to_csv(
    "data/audit_posisi.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nFile audit berhasil disimpan!")
print("Lokasi: data/audit_posisi.csv")

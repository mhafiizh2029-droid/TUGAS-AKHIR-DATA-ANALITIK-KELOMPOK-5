import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca data mentah
df = pd.read_csv("data/raw_data.csv")

# Kata kunci pekerjaan TI yang jelas
it_keywords = [
    "software engineer", "software developer",
    "backend", "back-end", "frontend", "front-end",
    "full stack", "fullstack", "programmer",
    "web developer", "mobile developer",
    "android developer", "ios developer",
    "data scientist", "data analyst", "data engineer",
    "machine learning", "ai engineer",
    "cybersecurity", "security engineer",
    "devops", "site reliability", "sre",
    "cloud engineer", "network engineer",
    "database administrator", "system administrator",
    "systems administrator", "it support",
    "qa engineer", "quality assurance engineer",
    "test automation", "automation engineer",
    "ui designer", "ux designer", "product designer",
    "technical support engineer", "solutions architect",
    "devsecops", "platform engineer"
]

# Kata kunci pekerjaan yang harus diperiksa manual
review_keywords = [
    "engineer", "engineering", "analyst",
    "architect", "technical", "technology",
    "product manager", "product lead",
    "consultant", "research", "designer",
    "scientist", "operations", "implementation"
]

# Kata kunci non-TI yang jelas
non_it_keywords = [
    "recruiter", "human resources", "hr manager",
    "social media specialist", "marketing manager",
    "creative director", "sales representative",
    "account executive", "teacher", "translator",
    "transport planner", "civil engineer",
    "structural engineer", "financial advisor"
]

def classify(position):
    title = str(position).lower()

    if any(word in title for word in it_keywords):
        return "Relevan TI"

    if any(word in title for word in non_it_keywords):
        return "Tidak Relevan"

    if any(word in title for word in review_keywords):
        return "Perlu Ditinjau"

    return "Tidak Relevan"


# Melakukan klasifikasi
df["audit_relevansi_v2"] = df["position"].apply(classify)

# Ringkasan hasil
print("=" * 50)
print("HASIL AUDIT RELEVANSI VERSI 2")
print("=" * 50)

print(df["audit_relevansi_v2"].value_counts())

# Menyimpan hasil audit
df.to_csv(
    "data/audit_relevansi_v2.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nFile berhasil disimpan!")
print("Lokasi: data/audit_relevansi_v2.csv")
print("Total data:", len(df))

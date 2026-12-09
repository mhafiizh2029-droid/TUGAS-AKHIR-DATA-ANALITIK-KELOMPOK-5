import pandas as pd
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

# Membaca dataset asli
df = pd.read_csv("data/raw_data.csv")

# Kata kunci pekerjaan TI yang kuat
it_keywords = [
    "software engineer", "software developer",
    "python developer", "java developer",
    "web developer", "front end developer",
    "frontend developer", "back end developer",
    "backend developer", "full stack developer",
    "ui developer", "mobile developer",
    "android developer", "ios developer",
    "data scientist", "data analyst",
    "data engineer", "machine learning engineer",
    "ai engineer", "cybersecurity",
    "cyber security", "security engineer",
    "devops", "devsecops",
    "site reliability", "sre",
    "cloud engineer", "network engineer",
    "database administrator", "system administrator",
    "systems administrator", "it manager",
    "it support", "qa engineer",
    "quality assurance", "test automation",
    "solutions architect", "solution architect",
    "platform engineer", "atlassian cloud administrator",
    "software assurance", "programmer",
    "ui designer", "ux designer", "product designer",
    "infrastructure engineer", "software architect"
]

# Pekerjaan yang perlu pemeriksaan manual
review_keywords = [
    "developer relations", "solutions developer",
    "technical", "technology", "engineer",
    "engineering", "analyst", "architect",
    "product manager", "product lead",
    "consultant", "research", "scientist",
    "operations", "implementation", "python",
    "security analyst", "quality engineer",
    "sales engineer", "applied scientist"
]

# Kata yang mengindikasikan bidang non-TI
non_it_keywords = [
    "recruiter", "human resources",
    "social media", "creative director",
    "account executive", "sales representative",
    "marketing manager", "teacher",
    "translator", "transport planner",
    "civil engineer", "structural engineer",
    "video editor", "content creator",
    "administrative assistant", "accountant"
]

# Teknologi yang dicari dalam deskripsi
tech_keywords = [
    "python", "java", "javascript", "typescript",
    "react", "angular", "node.js", "sql",
    "database", "api", "software development",
    "programming", "cloud computing", "aws",
    "azure", "gcp", "kubernetes", "docker",
    "cybersecurity", "machine learning",
    "artificial intelligence", "network",
    "devops", "linux", "git", "terraform"
]

def classify(row):
    title = str(row["position"]).lower()
    description = str(row["description"]).lower()

    # Prioritas 1: Pekerjaan non-TI yang jelas
    if any(word in title for word in non_it_keywords):
        return "Tidak Relevan"

    # Prioritas 2: Pekerjaan TI yang jelas
    if any(word in title for word in it_keywords):
        return "Relevan TI"

    # Prioritas 3: Pekerjaan yang perlu diperiksa
    if any(word in title for word in review_keywords):
        return "Perlu Ditinjau"

    # Prioritas 4: Teknologi ditemukan di deskripsi
    if any(word in description for word in tech_keywords):
        return "Perlu Ditinjau"

    return "Tidak Relevan"


# Jalankan klasifikasi
df["audit_relevansi_v3"] = df.apply(classify, axis=1)

# Ringkasan
print("=" * 50)
print("HASIL AUDIT RELEVANSI VERSI 3")
print("=" * 50)

print(df["audit_relevansi_v3"].value_counts())

# Simpan hasil
df.to_csv(
    "data/audit_relevansi_v3.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nFile berhasil disimpan!")
print("Lokasi: data/audit_relevansi_v3.csv")
print("Total data:", len(df))

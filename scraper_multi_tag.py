"""
Project Kelompok 5 - Pasar Kerja Remote TI
Mengumpulkan lowongan dari beberapa tag Remote OK Public API.

Install:
    python -m pip install requests pandas

Jalankan:
    python scraper.py

Output:
    data/raw_data.csv

Catatan:
- API Remote OK mendukung filter tag. Setiap tag dapat mengembalikan lowongan
  yang sama, sehingga data digabung lalu diduplikasi berdasarkan job_id.
- Jumlah akhir tidak dijamin mencapai 200; cek hasil terminal.
- Simpan sumber dan tautan lowongan. Saat menampilkan data, sebut Remote OK
  sebagai sumber dan tautkan kembali ke postingan aslinya.
"""

import re
import sys
import time
from pathlib import Path
import os

# Pastikan semua path relatif mengacu ke folder project.
PROJECT_DIR = Path(__file__).resolve().parent
os.chdir(PROJECT_DIR)

import pandas as pd
import requests

BASE_URL = "https://remoteok.com/api"
TAGS = ["dev", "python", "data", "devops", "engineer", "security", "sql"]
OUTPUT_DIR = Path("data")
OUTPUT_FILE = OUTPUT_DIR / "raw_data.csv"

IT_KEYWORDS = {
    "software", "developer", "programmer", "programming", "engineer",
    "engineering", "frontend", "front-end", "backend", "back-end",
    "fullstack", "full-stack", "web", "mobile", "android", "ios",
    "python", "java", "javascript", "typescript", "react", "node",
    "php", "golang", "ruby", "rust", "sql", "database", "data",
    "analyst", "analytics", "machine learning", "artificial intelligence",
    "ai", "cloud", "devops", "security", "cybersecurity", "network",
    "qa", "quality assurance", "testing", "it support", "sysadmin",
    "systems administrator", "infrastructure", "technical", "technology"
}


def clean_text(value):
    if value is None:
        return ""
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", str(value))).strip()


def is_it_related(position, tags, description):
    combined = " ".join([
        clean_text(position), clean_text(tags), clean_text(description)
    ]).lower()
    return any(word in combined for word in IT_KEYWORDS)


def fetch_jobs(session, tag=None):
    params = {"tag": tag} if tag else None
    response = session.get(BASE_URL, params=params, timeout=30)
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, list):
        raise ValueError("Respons API bukan daftar JSON.")
    return [
        item for item in payload
        if isinstance(item, dict) and item.get("position")
    ]


def main():
    session = requests.Session()
    session.headers.update({
        "User-Agent": "Kelompok5-DataAnalytics-StudentProject/1.0"
    })

    collected = []
    print("Mengambil lowongan dari Remote OK berdasarkan tag...")

    # Ambil feed umum, lalu feed kategori teknologi.
    tags_to_fetch = [None] + TAGS

    for tag in tags_to_fetch:
        label = tag if tag else "semua"
        try:
            jobs = fetch_jobs(session, tag)
            collected.extend(jobs)
            print(f"Tag {label:10s}: {len(jobs)} lowongan diterima")
        except (requests.RequestException, ValueError) as exc:
            print(f"Tag {label:10s}: gagal diambil ({exc})")
        time.sleep(1)

    if not collected:
        print("Tidak ada lowongan yang berhasil diambil.")
        sys.exit(1)

    rows = []
    for job in collected:
        tags = job.get("tags") or []
        tags_text = ", ".join(map(str, tags)) if isinstance(tags, list) else str(tags)

        rows.append({
            "job_id": str(job.get("id", "")).strip(),
            "date": job.get("date", ""),
            "position": clean_text(job.get("position")),
            "company": clean_text(job.get("company")),
            "location": clean_text(job.get("location")),
            "tags": tags_text,
            "salary_min": pd.to_numeric(job.get("salary_min"), errors="coerce"),
            "salary_max": pd.to_numeric(job.get("salary_max"), errors="coerce"),
            "description": clean_text(job.get("description")),
            "job_url": job.get("url") or job.get("apply_url") or "",
            "source": "Remote OK",
            "is_it_related": is_it_related(
                job.get("position", ""), tags_text, job.get("description", "")
            )
        })

    df = pd.DataFrame(rows)

    # Hapus duplikat berdasarkan ID. Jika ID kosong, gunakan kombinasi
    # judul, perusahaan, dan URL sebagai pengenal cadangan.
    has_id = df["job_id"].ne("")
    with_id = df[has_id].drop_duplicates(subset=["job_id"], keep="first")
    without_id = df[~has_id].drop_duplicates(
        subset=["position", "company", "job_url"], keep="first"
    )
    df = pd.concat([with_id, without_id], ignore_index=True)

    # Simpan semua lowongan unik agar proses pemilihan TI dapat diperiksa.
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8-sig")

    it_df = df[df["is_it_related"] == True]
    salary_rows = (
        df["salary_min"].fillna(0).gt(0) |
        df["salary_max"].fillna(0).gt(0)
    ).sum()

    print("\n========== RINGKASAN ==========")
    print(f"Total hasil mentah dari semua feed : {len(collected)}")
    print(f"Total lowongan unik                : {len(df)}")
    print(f"Perkiraan lowongan terkait TI      : {len(it_df)}")
    print(f"Lowongan dengan informasi gaji    : {salary_rows}")
    print(f"Kolom dataset                     : {len(df.columns)}")
    print(f"File tersimpan                    : {OUTPUT_FILE.resolve()}")

    if len(it_df) < 200:
        print(
            "\nPERHATIAN: Lowongan yang ditandai terkait TI belum mencapai "
            "200 baris. Periksa relevansi secara manual; jika masih kurang, "
            "kita perlu menambah sumber data lain yang sesuai."
        )
    else:
        print(
            "\nTarget awal 200 lowongan terkait TI tercapai menurut penandaan "
            "kata kunci. Tetap lakukan validasi manual sebelum EDA."
        )

    print("\nSumber: Remote OK — https://remoteok.com/")
    print("Feed: https://remoteok.com/api")


if __name__ == "__main__":
    main()

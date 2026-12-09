# Project Kelompok 5 — Dashboard Lowongan Kerja TI

Proyek ini mengolah lowongan kerja dari Remote OK, mengaudit relevansi bidang TI, menyiapkan pemeriksaan manual, dan menyajikan hasilnya dalam dashboard web statis.

## Isi proyek

- `index.html` — halaman masuk yang mengarahkan ke dashboard.
- `dashboard/` — dashboard HTML, CSS, JavaScript, dan `data.json`.
- `data/` — dataset mentah dan hasil audit CSV.
- `manual_review_v3.xlsx` — keputusan pemeriksaan manual.
- File `.py` di folder utama — skrip pipeline analisis Python.
- `python/streamlit_app.py` — aplikasi Streamlit lama (opsional), dipisahkan agar tidak dikenali Vercel sebagai fungsi Python.
- `python/requirements.txt` — dependensi untuk menjalankan Streamlit.

## Deploy ke GitHub dan Vercel

1. Ekstrak ZIP ini.
2. Buat repository baru di GitHub.
3. Upload **seluruh isi folder `PROJECT_KELOMPOK_5_VERCEL_FIX`**, bukan ZIP-nya dan bukan folder pembungkus luarnya. Pastikan `index.html`, `vercel.json`, `dashboard/`, dan `data/` terlihat di root repository.
4. Import repository itu di Vercel.
5. Framework Preset: **Other**.
6. Build Command: kosong / None. Output Directory: `.` (root). Install Command: kosong / None.
7. Deploy.

Penting: jangan mengembalikan file bernama `app.py` ke root repository. Vercel sebelumnya gagal karena mendeteksi `app.py` Streamlit sebagai Python Function. File tersebut sekarang berada di `python/streamlit_app.py`.

## Uji dashboard di komputer

Buka folder proyek di VS Code, lalu jalankan Live Server pada `dashboard/index.html`. Alternatif dari folder utama:

```bash
python -m http.server 8000
```

Buka `http://localhost:8000` di browser.

## Menjalankan Streamlit lama (opsional)

Dari folder utama proyek, jalankan:

```bash
python -m pip install -r python/requirements.txt
python -m streamlit run python/streamlit_app.py
```

Aplikasi Streamlit membaca dataset dari folder utama proyek.

## Data dashboard

Dashboard membaca `dashboard/data.json`. Jika CSV atau Excel sumber diperbarui, JSON dashboard perlu dibuat ulang agar tampilannya mengikuti perubahan terbaru.

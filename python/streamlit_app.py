from pathlib import Path
import pandas as pd
import streamlit as st

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"
AUDIT_FILE = DATA_DIR / "audit_relevansi_v3.csv"
MANUAL_FILE = PROJECT_DIR / "manual_review_v3.xlsx"

st.set_page_config(
    page_title="Dashboard Lowongan Kerja TI",
    page_icon="💻",
    layout="wide",
)

@st.cache_data
def load_data():
    if not AUDIT_FILE.exists():
        raise FileNotFoundError(
            "Dataset audit belum ditemukan. Jalankan dulu: "
            "python audit_relevansi_v3.py"
        )

    data = pd.read_csv(AUDIT_FILE, low_memory=False)
    data["job_id"] = data["job_id"].astype(str)
    data["hasil_akhir"] = data["audit_relevansi_v3"]
    data["status_tinjauan"] = "Belum ditinjau manual"

    if MANUAL_FILE.exists():
        try:
            manual = pd.read_excel(MANUAL_FILE, engine="openpyxl")
        except ImportError as exc:
            raise RuntimeError(
                "Library openpyxl belum terpasang. Jalankan "
                "python -m pip install openpyxl."
            ) from exc

        required = {"job_id", "keputusan_manual", "alasan"}
        if required.issubset(manual.columns):
            manual["job_id"] = manual["job_id"].astype(str)
            manual = manual.drop_duplicates(subset="job_id", keep="last")
            manual = manual[["job_id", "keputusan_manual", "alasan"]]
            data = data.merge(manual, on="job_id", how="left")
            has_manual = data["keputusan_manual"].notna()
            data.loc[has_manual, "hasil_akhir"] = data.loc[has_manual, "keputusan_manual"]
            data.loc[has_manual, "status_tinjauan"] = "Sudah ditinjau manual"
        else:
            raise ValueError(
                "Kolom job_id, keputusan_manual, dan alasan harus tersedia "
                "di manual_review_v3.xlsx."
            )
    else:
        data["keputusan_manual"] = pd.NA
        data["alasan"] = pd.NA

    return data


st.title("💻 Dashboard Lowongan Kerja Bidang TI")
st.caption("Analisis lowongan kerja remote berdasarkan dataset Remote OK dan hasil audit relevansi.")

try:
    df = load_data()
except Exception as exc:
    st.error(str(exc))
    st.info("Periksa file dataset dan jalankan proses audit terlebih dahulu.")
    st.stop()

# Sidebar filter
st.sidebar.header("Filter Data")
status_options = ["Semua"] + sorted(df["hasil_akhir"].dropna().unique().tolist())
selected_status = st.sidebar.selectbox("Kategori relevansi", status_options)
search_text = st.sidebar.text_input("Cari posisi atau perusahaan")

filtered = df.copy()
if selected_status != "Semua":
    filtered = filtered[filtered["hasil_akhir"] == selected_status]
if search_text.strip():
    needle = search_text.strip().lower()
    mask = (
        filtered["position"].fillna("").str.lower().str.contains(needle, regex=False)
        | filtered["company"].fillna("").str.lower().str.contains(needle, regex=False)
    )
    filtered = filtered[mask]

# Ringkasan utama
manual_count = int((df["status_tinjauan"] == "Sudah ditinjau manual").sum())
review_count = int((df["hasil_akhir"] == "Perlu Ditinjau").sum())
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total lowongan", f"{len(df):,}")
col2.metric("Relevan TI", f"{int((df['hasil_akhir'] == 'Relevan TI').sum()):,}")
col3.metric("Tidak relevan", f"{int((df['hasil_akhir'] == 'Tidak Relevan').sum()):,}")
col4.metric("Perlu ditinjau", f"{review_count:,}")

st.divider()
left, right = st.columns(2)
with left:
    st.subheader("Komposisi relevansi pekerjaan")
    counts = df["hasil_akhir"].value_counts().rename_axis("Kategori").reset_index(name="Jumlah")
    st.bar_chart(counts.set_index("Kategori"))
with right:
    st.subheader("Progres pemeriksaan manual")
    progress = pd.DataFrame({
        "Status": ["Sudah ditinjau", "Belum ditinjau"],
        "Jumlah": [manual_count, len(df) - manual_count],
    })
    st.bar_chart(progress.set_index("Status"))
    st.caption(f"{manual_count} dari {len(df)} lowongan sudah memiliki keputusan manual.")

st.divider()
st.subheader(f"Daftar lowongan ({len(filtered)} data)")
show_cols = [
    "position", "company", "location", "tags", "hasil_akhir",
    "status_tinjauan", "keputusan_manual", "alasan", "job_url"
]
show_cols = [c for c in show_cols if c in filtered.columns]
st.dataframe(
    filtered[show_cols],
    use_container_width=True,
    hide_index=True,
    column_config={
        "position": st.column_config.TextColumn("Posisi", width="large"),
        "company": st.column_config.TextColumn("Perusahaan"),
        "location": st.column_config.TextColumn("Lokasi"),
        "hasil_akhir": st.column_config.TextColumn("Kategori akhir"),
        "status_tinjauan": st.column_config.TextColumn("Status pemeriksaan"),
        "job_url": st.column_config.LinkColumn("Link lowongan", display_text="Buka lowongan"),
    },
)

csv_bytes = filtered.to_csv(index=False).encode("utf-8-sig")
st.download_button(
    "Unduh data sesuai filter (CSV)",
    data=csv_bytes,
    file_name="hasil_filter_lowongan_ti.csv",
    mime="text/csv",
)

st.caption("Sumber data: Remote OK. Kategori akhir menggunakan keputusan manual jika tersedia; data lainnya mengikuti audit relevansi versi 3.")

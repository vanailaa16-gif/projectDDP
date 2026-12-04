
import streamlit as st
from pathlib import Path

# KONFIGURASI APLIKASI
st.set_page_config(
    page_title="Antri Sehat",
    page_icon="🏥",
    layout="wide"
)

BASE_DIR = Path(__file__).parent
CSS_FILE = BASE_DIR / "style.css"


# MEMUAT CSS
if CSS_FILE.exists():
    with open(CSS_FILE, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


# DATA DOKTER
if "dokter" not in st.session_state:

    st.session_state.dokter = {
        "Poli Umum": {
            "nama": "dr. Nicholas",
            "kode": "U",
            "hari": "Senin",
            "hari_ke": 0,
            "jam": ["08:00", "09:00", "10:00", "11:00"],
            "praktik": "08:00 - 12:00",
            "ruang": "Ruang 1"
        },

        "Poli Anak": {
            "nama": "dr. Alex",
            "kode": "A",
            "hari": "Selasa",
            "hari_ke": 1,
            "jam": ["09:00", "10:00", "11:00", "12:00"],
            "praktik": "09:00 - 13:00",
            "ruang": "Ruang 2"
        },

        "Poli Gigi": {
            "nama": "dr. Grace",
            "kode": "G",
            "hari": "Rabu",
            "hari_ke": 2,
            "jam": ["10:00", "11:00", "12:00", "13:00"],
            "praktik": "10:00 - 14:00",
            "ruang": "Ruang 3"
        }
    }

# DATA ANTREAN (disimpan di session)
if "antrean" not in st.session_state:
    st.session_state.antrean = []


# DAFTAR HALAMAN
halaman = st.navigation(
    [
        st.Page(
            "beranda.py",
            title="Beranda",
            icon="🏠"
        ),

        st.Page(
            "pendaftaran.py",
            title="Pendaftaran Pasien",
            icon="📝"
        ),

        st.Page(
            "AntrianSaya.py",
            title="Status Antrian Saya",
            icon="🎟️"
        ),

        st.Page(
            "jadwaldokter.py",
            title="Jadwal Dokter",
            icon="📅"
        ),
    ],
    position="hidden"
)


# SIDEBAR MENU
with st.sidebar:

    st.title("🏥 ANTRI SEHAT")

    st.caption("Sistem Informasi Antrean Pasien")

    st.divider()

    st.subheader("MENU PASIEN")

    st.page_link(
        "beranda.py",
        label="Beranda",
        icon="🏠"
    )

    st.page_link(
        "pendaftaran.py",
        label="Pendaftaran Pasien",
        icon="📝"
    )

    st.page_link(
        "AntrianSaya.py",
        label="Status Antrian Saya",
        icon="🎟️"
    )

    st.page_link(
        "jadwaldokter.py",
        label="Jadwal Dokter",
        icon="📅"
    )


    st.divider()

    st.caption("Antri Sehat © 2026")

# MENJALANKAN HALAMAN
halaman.run()

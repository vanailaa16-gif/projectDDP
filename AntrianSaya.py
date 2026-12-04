import streamlit as st
from datetime import date

st.title("🎟️ Status Antrian Saya")

kode = st.text_input("Masukkan nomor antrean Anda", placeholder="Contoh: U-001").strip().upper()

if kode:
    # Ambil jadwal dengan kode ini, urutkan dari tanggal terdekat
    cocok = sorted(
        [p for p in st.session_state.antrean if p["kode"] == kode],
        key=lambda p: p["tanggal"]
    )

    if not cocok:
        st.error("Nomor antrean tidak ditemukan.")
    else:
        # Pilih jadwal terdekat yang belum lewat
        pasien = next((p for p in cocok if p["tanggal"] >= date.today()), cocok[-1])
        dokter = st.session_state.dokter[pasien["poli"]]

        # Status otomatis dari tanggal
        if pasien["tanggal"] > date.today():
            status = "✅ Sudah terdaftar"
        elif pasien["tanggal"] == date.today():
            status = "📍 Jadwal hari ini"
        else:
            status = "⏹️ Jadwal sudah lewat"

        st.metric("Status", status)

        with st.container(border=True):
            st.subheader(f"Nomor {kode}")
            st.write(f"*Nama:* {pasien['nama']}")
            st.write(f"*Poli:* {pasien['poli']} ({dokter['nama']}, {dokter['ruang']})")
            st.write(f"*Jadwal:* {pasien['tanggal']:%d-%m-%Y}, pukul {pasien['jam']}")
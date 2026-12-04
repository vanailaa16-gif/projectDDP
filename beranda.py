
import streamlit as st
from datetime import date, timedelta

st.title("🏥 ANTRI SEHAT")
st.write("Selamat datang di layanan antrean pasien.")

# PANDUAN DAN KONTAK
col_a, col_b = st.columns(2)
with col_a:
    with st.expander("📝 Cara Mendaftar"):
        st.markdown(
            "1. Buka menu *Pendaftaran Pasien* atau klik tombol *ambil antrean* dibawah\n"
            "2. Isi data diri dan pilih poli serta tanggal\n"
            "3. klik *Ambil Nomor antrean* Anda\n"
            "4. Datang 15 menit sebelum jadwal\n\n"
        )
with col_b:
    with st.expander("📞 Kontak & Darurat"):
        st.markdown(
            "- Telepon: (021) 000-0000\n"
            "- WhatsApp: 0812-0000-0000\n"
            "- Alamat: Jl. Merpati Putih No. 1\n"
            "- *IGD 24 jam: (021) 000-0001*"
            )

    st.divider()

    
# SISA KUOTA JADWAL
st.divider()
st.subheader("📅 Sisa Kuota Jadwal Terdekat")

semua = st.session_state.antrean

for poli, dokter in st.session_state.dokter.items():

    selisih = (
        dokter["hari_ke"] - date.today().weekday()
    ) % 7

    tanggal = date.today() + timedelta(days=selisih)

    terdaftar = sum(
        1 for pasien in semua
        if pasien["poli"] == poli
        and pasien["tanggal"] == tanggal
    )

    sisa = max(0, 20 - terdaftar)

    st.write(
        f"**{poli}** ({tanggal:%d-%m-%Y}): "
        f"{sisa} dari 20 kuota tersedia"
    )

# TOMBOL PENDAFTARAN
st.divider()

if st.button("🎫 Ambil Antrean", type="primary"):
    st.switch_page("pendaftaran.py")

st.divider()


# GRAFIK KUNJUNGAN PASIEN
st.title("📊 Grafik Kunjungan Pasien")

semua = st.session_state.antrean

if semua:
    daftar_poli = list(st.session_state.dokter)
    semua_poli = [pasien["poli"] for pasien in semua]
    jumlah = [semua_poli.count(poli) for poli in daftar_poli]

    st.bar_chart({"Poli": daftar_poli, "Jumlah": jumlah}, x="Poli", y="Jumlah")
else:
    st.info("Belum ada data pendaftaran.")
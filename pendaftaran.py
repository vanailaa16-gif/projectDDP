import streamlit as st
from datetime import date, datetime, timedelta

st.title("🎫 Pendaftaran Pasien")

def tampilkan_tabel():
    """Tabel pasien yang sudah mendaftar."""
    st.divider()
    st.subheader("👥 Daftar Pasien yang Sudah Mendaftar")

    if st.session_state.antrean:
        tabel = [
            {
                "No. Antrean": pasien["kode"],
                "Nama Pasien": pasien["nama"],
                "Poli": pasien["poli"],
                "Tanggal": f"{pasien['tanggal']:%d-%m-%Y}",
                "Jam": pasien["jam"],
            }
            for pasien in sorted(
                st.session_state.antrean,
                key=lambda x: (x["tanggal"], x["poli"], x["kode"])
            )
        ]
        st.dataframe(tabel, hide_index=True, use_container_width=True)
    else:
        st.info("Belum ada pasien yang mendaftar.")


st.subheader("📝 Formulir Pendaftaran")

nama = st.text_input("Nama Lengkap")

poli = st.selectbox(
    "Pilih Poli",
    list(st.session_state.dokter.keys())
)

dokter = st.session_state.dokter[poli]

# Mencari tanggal praktik terdekat (maksimal 4 minggu ke depan)
hari_ini = date.today()
batas_akhir = hari_ini + timedelta(days=28)
daftar_tanggal = [
    hari_ini + timedelta(days=i)
    for i in range(29)
    if (hari_ini + timedelta(days=i)).weekday() == dokter["hari_ke"]
]

# Menghapus jadwal hari ini jika semua jam sudah lewat
jam_sekarang = datetime.now().strftime("%H:%M")

if daftar_tanggal and daftar_tanggal[0] == hari_ini:
    jam_tersedia_hari_ini = [
        jam for jam in dokter["jam"]
        if jam > jam_sekarang
    ]

    if not jam_tersedia_hari_ini:
        daftar_tanggal.pop(0)

st.info(
    f"""
    **Dokter:** {dokter['nama']}

    **Hari Praktik:** {dokter['hari']}

    **Jam Praktik:** {dokter['praktik']}

    **Ruangan:** {dokter['ruang']}
    """
)

if daftar_tanggal:
    # Kalender: default = jadwal praktik terdekat
    tanggal_kunjungan = st.date_input(
        "Pilih Tanggal Kunjungan",
        value=daftar_tanggal[0],
        min_value=hari_ini,
        max_value=batas_akhir,
        format="DD/MM/YYYY",
        key=f"tanggal_{poli}"
    )

    if tanggal_kunjungan not in daftar_tanggal:
        st.error(
            f"{poli} hanya praktik pada hari {dokter['hari']}. "
            f"Silakan pilih tanggal yang jatuh pada hari {dokter['hari']}."
        )
        tampilkan_tabel()
        st.stop()

    jam_tersedia = dokter["jam"]

    if tanggal_kunjungan == hari_ini:
        jam_tersedia = [
            jam for jam in dokter["jam"]
            if jam > jam_sekarang
        ]

    jam = st.selectbox(
        "Pilih Jam Kunjungan",
        jam_tersedia
    )

    if st.button("Ambil Nomor Antrean", type="primary"):

        terdaftar = [
            pasien for pasien in st.session_state.antrean
            if pasien["poli"] == poli
            and pasien["tanggal"] == tanggal_kunjungan
        ]

        nama_sama = [
            pasien for pasien in terdaftar
            if pasien["nama"].lower() == nama.strip().lower()
        ]

        if not nama.strip():
            st.error("Nama pasien harus diisi.")

        elif nama_sama:
            st.error("Nama pasien sudah terdaftar pada jadwal tersebut.")

        elif len(terdaftar) >= 20:
            st.error("Kuota pendaftaran untuk jadwal ini sudah penuh.")

        else:
            kode = f"{dokter['kode']}-{len(terdaftar) + 1:03d}"

            pasien_baru = {
                "kode": kode,
                "nama": nama.strip(),
                "poli": poli,
                "tanggal": tanggal_kunjungan,
                "jam": jam
            }

            st.session_state.antrean.append(pasien_baru)

            st.session_state.pesan = (
                f"Pendaftaran berhasil! Nomor antrean Anda: {kode}"
            )

            st.rerun()

# untuk menampilkan pesan pendaftaran berhasil
    if "pesan" in st.session_state:
        st.success(st.session_state.pesan)
        del st.session_state.pesan

else:
    st.warning("Tidak ada jadwal praktik yang tersedia.")

tampilkan_tabel()

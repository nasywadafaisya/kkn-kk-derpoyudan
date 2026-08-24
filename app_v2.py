import streamlit as st
import pandas as pd
import plotly.express as px
import os
import base64
from datetime import date

# 1. KONFIGURASI HALAMAN
st.set_page_config(
    page_title="Sistem Data Kartu Keluarga Derpoyudan",
    layout="wide"
)

FILE_DATABASE = "data_kk_derpoyudan.csv"
FILE_CSS = "style.css"
FILE_BG_DASHBOARD = "bg.jpg"

KOLOM_STANDAR = [
    "No KK", "NIK", "Nama", "RT/RW", "Jenis Kelamin", "SHDK", 
    "Tempat Lahir", "Tanggal Lahir", "Kelompok Usia", 
    "Pendidikan", "Pekerjaan", "Status Perkawinan", "Tanggal Perkawinan", 
    "Nama Ayah", "Nama Ibu", "No Paspor", "No KITAP"
]

# 2. FUNGSI LOAD STYLESHEET & BACKGROUND
def load_css(css_file):
    if os.path.exists(css_file):
        with open(css_file, "r") as css_f:
            st.markdown(f"<style>{css_f.read()}</style>", unsafe_allow_html=True)

def apply_dashboard_bg(css_file, bg_image):
    if os.path.exists(css_file) and os.path.exists(bg_image):
        with open(bg_image, "rb") as img_f:
            encoded_string = base64.b64encode(img_f.read()).decode()
        with open(css_file, "r") as css_f:
            css_content = css_f.read()
        final_css = css_content.replace("VAR_BASE64_IMAGE", encoded_string)
        st.markdown(f"<style>{final_css}</style>", unsafe_allow_html=True)

# 3. FUNGSI PENYESUAIAN GRAFIK
def make_chart_transparent(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#FFFFFF"),
        legend=dict(font=dict(color="#FFFFFF")),
        margin=dict(l=20, r=20, t=30, b=20)
    )
    fig.update_xaxes(title_font=dict(color="#FFFFFF"), tickfont=dict(color="#FFFFFF"), gridcolor="rgba(255,255,255,0.15)")
    fig.update_yaxes(title_font=dict(color="#FFFFFF"), tickfont=dict(color="#FFFFFF"), gridcolor="rgba(255,255,255,0.15)")
    return fig

# 4. INITIAL STATE
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# A. HALAMAN LOGIN
if not st.session_state['logged_in']:
    load_css(FILE_CSS)
    
    st.markdown("""
        <script>
            var element = window.parent.document.querySelector('.stApp');
            if (element) {
                element.classList.remove('dashboard-bg');
            }
        </script>
    """, unsafe_allow_html=True)

    st.markdown("<div style='height: 12vh;'></div>", unsafe_allow_html=True)
    
    col_left, col_center, col_right = st.columns([1, 1.1, 1])
    
    with col_center:
        st.markdown('<div class="login-box-target"></div>', unsafe_allow_html=True)
        st.markdown("<h2 style='text-align: center; color: #ffffff; margin-bottom: 4px;'>Login Perangkat Desa</h2>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center; color: #e2e8f0; font-size: 13px; font-weight: 500; margin-bottom: 20px;'>Sistem Informasi KK Dusun Derpoyudan<br>Kalurahan Tirtorahayu</p>", unsafe_allow_html=True)
        
        user = st.text_input("Username", placeholder="Masukkan username")
        pwd = st.text_input("Password", type="password", placeholder="Masukkan password")
        
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Masuk ke Sistem", type="primary", use_container_width=True):
            if user == "admin" and (pwd == "123" or pwd == "tirtorahayu123"):
                st.session_state['logged_in'] = True
                st.rerun()
            else:
                st.error("⚠️ Username atau Password salah")

# B. DASHBOARD UTAMA
else:
    apply_dashboard_bg(FILE_CSS, FILE_BG_DASHBOARD)
    
    st.markdown("""
        <script>
            var element = window.parent.document.querySelector('.stApp');
            if (element) {
                element.classList.add('dashboard-bg');
            }
        </script>
    """, unsafe_allow_html=True)

    col_h1, col_h2 = st.columns([4, 0.4])
    with col_h1:
        st.title("Sistem Informasi & Statistik KK Dusun Derpoyudan")
        st.caption("Kalurahan Tirtorahayu, Kapanewon Galur, Kabupaten Kulon Progo, Yogyakarta")
    with col_h2:
        if st.button("Logout", use_container_width=True):
            st.session_state['logged_in'] = False
            st.rerun()

    st.divider()

    tab1, tab2, tab3, tab4 = st.tabs(["📝 Input Satuan", "📁 Import (Excel/CSV)", "📈 Dashboard Statistik", "⚙️ Kelola & Edit Data"])

    # TAB 1: FORM INPUT SATUAN
    with tab1:
        st.subheader("Form Pendataan Individu / Anggota KK")
        
        with st.form("form_warga", clear_on_submit=True):
            st.markdown("Data Identitas & Wilayah")
            col1, col2 = st.columns(2)
            
            with col1:
                no_kk = st.text_input("No. Kartu Keluarga (KK)", max_chars=16, help="Tepat 16 angka")
                nik = st.text_input("NIK Anggota Keluarga", max_chars=16, help="Tepat 16 angka")
                nama = st.text_input("Nama Lengkap")
                rt_rw = st.selectbox(
                    "RT / Wilayah", 
                    ["RT 26 / Derpoyudan", "RT 27 / Derpoyudan", "RT 28 / Derpoyudan", "RT 29 / Derpoyudan"]
                )
                jenis_kelamin = st.radio("Jenis Kelamin", ["Laki-laki", "Perempuan"], horizontal=True)

            with col2:
                shdk = st.selectbox("Status Hubungan Dalam Keluarga (SHDK)", [
                    "Kepala Keluarga", "Suami", "Istri", "Anak"
                ])
                tempat_lahir = st.text_input("Tempat Lahir")
                tgl_lahir = st.date_input("Tanggal Lahir", min_value=date(1900, 1, 1), max_value=date.today())
                kelompok_usia = st.selectbox("Kelompok Usia", [
                    "0-5 th (Balita)", "6-12 th (Anak-anak)", "13-17 th (Remaja)", 
                    "18-59 th (Usia Produktif)", "60+ th (Lansia)"
                ])

            st.markdown("---")
            st.markdown("Status Sosial, Pekerjaan & Pendidikan")
            col3, col4 = st.columns(2)
            
            with col3:
                pendidikan = st.selectbox("Pendidikan Terakhir", [
                    "Tidak/Belum Sekolah", "SD/Sederajat", "SMP/Sederajat", 
                    "SMA/Sederajat", "D3/D4/S1", "S2/S3"
                ])
                pekerjaan = st.selectbox("Pekerjaan Utama", [
                    "Petani/Peternak", "Buruh", "PNS/TNI/Polri", 
                    "Karyawan Swasta", "Wiraswasta", "Ibu Rumah Tangga", 
                    "Pelajar/Mahasiswa", "Belum/Tidak Bekerja"
                ])

            with col4:
                status_kawin = st.selectbox("Status Perkawinan", [
                    "Belum Kawin", "Kawin", "Cerai Hidup", "Cerai Mati"
                ])
                tgl_kawin = st.text_input("Tanggal Perkawinan (Opsional)", placeholder="Format: DD-MM-YYYY atau Kosongkan")

            st.markdown("---")
            st.markdown("Data Orang Tua & Dokumen Imigrasi")
            col5, col6 = st.columns(2)
            
            with col5:
                nama_ayah = st.text_input("Nama Lengkap Ayah")
                nama_ibu = st.text_input("Nama Lengkap Ibu")

            with col6:
                no_paspor = st.text_input("No. Paspor (Opsional)", placeholder="Kosongkan jika tidak ada")
                no_kitap = st.text_input("No. KITAP / KITAS (Opsional)", placeholder="Kosongkan jika tidak ada")

            submit = st.form_submit_button("Simpan Data Warga", type="primary", use_container_width=True)

            if submit:
                if not (no_kk.isdigit() and len(no_kk) == 16):
                    st.error("⚠️ No. KK harus berupa angka dan tepat 16 digit!")
                elif not (nik.isdigit() and len(nik) == 16):
                    st.error("⚠️ NIK harus berupa angka dan tepat 16 digit!")
                elif not nama.strip():
                    st.warning("⚠️ Nama Lengkap wajib diisi!")
                else:
                    new_data = pd.DataFrame([{
                        "No KK": str(no_kk),
                        "NIK": str(nik),
                        "Nama": nama,
                        "RT/RW": rt_rw,
                        "Jenis Kelamin": jenis_kelamin,
                        "SHDK": shdk,
                        "Tempat Lahir": tempat_lahir,
                        "Tanggal Lahir": tgl_lahir.strftime('%d-%m-%Y'),
                        "Kelompok Usia": kelompok_usia,
                        "Pendidikan": pendidikan,
                        "Pekerjaan": pekerjaan,
                        "Status Perkawinan": status_kawin,
                        "Tanggal Perkawinan": tgl_kawin if tgl_kawin else "-",
                        "Nama Ayah": nama_ayah if nama_ayah else "-",
                        "Nama Ibu": nama_ibu if nama_ibu else "-",
                        "No Paspor": no_paspor if no_paspor else "-",
                        "No KITAP": no_kitap if no_kitap else "-"
                    }])
                    
                    if not os.path.exists(FILE_DATABASE):
                        new_data.to_csv(FILE_DATABASE, index=False)
                    else:
                        new_data.to_csv(FILE_DATABASE, mode='a', header=False, index=False)
                    
                    st.success(f"✅ Data {nama} (NIK: {nik}) berhasil disimpan!")

    # TAB 2: IMPORT MASSAL VIA EXCEL / CSV
    with tab2:
        st.subheader("Upload Data")
        st.info("Memasukkan puluhan/ratusan data warga sekaligus dari file Excel (.xlsx / .xls) atau CSV.")
        
        st.markdown("Unduh Template Excel")
        st.caption("Unduh template di bawah ini agar format header/kolom sesuai dengan sistem.")
        
        df_template = pd.DataFrame(columns=KOLOM_STANDAR)
        csv_template = df_template.to_csv(index=False).encode('utf-8')
        
        st.download_button(
            label="📥 Download Template Excel/CSV",
            data=csv_template,
            file_name="template_import_kk_derpoyudan.csv",
            mime="text/csv"
        )

        st.divider()

        st.markdown("Upload File Data Warga")
        uploaded_file = st.file_uploader("Pilih file Excel (.xlsx) atau CSV (.csv)", type=["xlsx", "xls", "csv"])

        if uploaded_file is not None:
            try:
                if uploaded_file.name.endswith('.csv'):
                    df_upload = pd.read_csv(uploaded_file, dtype={'No KK': str, 'NIK': str})
                else:
                    df_upload = pd.read_excel(uploaded_file, dtype={'No KK': str, 'NIK': str})

                df_upload.columns = df_upload.columns.astype(str).str.strip()

                st.markdown("##### Preview Data yang Dibaca:")
                st.dataframe(df_upload.head(10), use_container_width=True)

                mode_simpan = st.radio(
                    "Pilih Mode Penggabungan Data:",
                    ["Tambahkan ke Data yang Sudah Ada (Append)", "Ganti Seluruh Database (Overwrite)"],
                    horizontal=True
                )

                if st.button("🚀 Proses Import Data ke Sistem", type="primary"):
                    for col in KOLOM_STANDAR:
                        if col not in df_upload.columns:
                            df_upload[col] = "-"
                    
                    df_upload = df_upload[KOLOM_STANDAR]

                    if mode_simpan == "Ganti Seluruh Database (Overwrite)":
                        df_upload.to_csv(FILE_DATABASE, index=False)
                        st.success(f"🎉 Berhasil mengganti database! Total {len(df_upload)} data warga telah disimpan.")
                    else:
                        if not os.path.exists(FILE_DATABASE):
                            df_upload.to_csv(FILE_DATABASE, index=False)
                        else:
                            df_upload.to_csv(FILE_DATABASE, mode='a', header=False, index=False)
                        st.success(f"🎉 Berhasil menambahkan {len(df_upload)} data warga baru ke database!")
                    
                    st.rerun()

            except Exception as e:
                st.error(f"❌ Terjadi kesalahan saat membaca file: {e}")

    # TAB 3: DASHBOARD STATISTIK PER RT
    with tab3:
        if os.path.exists(FILE_DATABASE):
            try:
                df_all = pd.read_csv(FILE_DATABASE, dtype={'No KK': str, 'NIK': str}, on_bad_lines='skip')
            except Exception:
                df_all = pd.DataFrame(columns=KOLOM_STANDAR)

            if not df_all.empty:
                sub_tabs = st.tabs([
                    "📊 Semua Wilayah (Dusun)", 
                    "🏡 RT 26", 
                    "🏡 RT 27", 
                    "🏡 RT 28", 
                    "🏡 RT 29"
                ])

                rt_options = [
                    "Semua", 
                    "RT 26 / Derpoyudan", 
                    "RT 27 / Derpoyudan", 
                    "RT 28 / Derpoyudan", 
                    "RT 29 / Derpoyudan"
                ]

                for idx, sub_tab in enumerate(sub_tabs):
                    selected_rt = rt_options[idx]
                    
                    with sub_tab:
                        if selected_rt == "Semua":
                            df = df_all.copy()
                            st.caption("📌 Menampilkan data statistik gabungan seluruh RT di Dusun Derpoyudan.")
                        else:
                            df = df_all[df_all['RT/RW'] == selected_rt].copy()
                            st.caption(f"📌 Menampilkan khusus data statistik warga **{selected_rt}**.")

                        if not df.empty:
                            m1, m2, m3 = st.columns(3)
                            m1.metric("Total KK Terdaftar", df['No KK'].nunique())
                            m2.metric("Total Jiwa Terdata", len(df))
                            m3.metric("Jumlah Lansia (60+)", len(df[df['Kelompok Usia'] == '60+ th (Lansia)']))

                            st.divider()

                            if selected_rt == "Semua":
                                st.markdown("#### Total Penduduk per RT")
                                df_rt = df['RT/RW'].value_counts().reset_index()
                                df_rt.columns = ['RT/RW', 'Jumlah Warga']
                                df_rt = df_rt.sort_values(by='RT/RW')

                                fig_rt = px.bar(
                                    df_rt, x='RT/RW', y='Jumlah Warga', 
                                    text='Jumlah Warga',
                                    color='RT/RW',
                                    color_discrete_sequence=px.colors.qualitative.Pastel
                                )
                                fig_rt.update_traces(textposition='outside')
                                fig_rt = make_chart_transparent(fig_rt)
                                st.plotly_chart(fig_rt, use_container_width=True, key=f"chart_rt_{idx}")

                                st.divider()

                            col_chart1, col_chart2 = st.columns(2)

                            with col_chart1:
                                st.markdown("#### Kelompok Usia")
                                df_usia = df['Kelompok Usia'].value_counts().reset_index()
                                df_usia.columns = ['Kelompok Usia', 'Jumlah']
                                fig_usia = px.bar(
                                    df_usia, x="Kelompok Usia", y="Jumlah",
                                    text="Jumlah", color="Kelompok Usia",
                                    color_discrete_sequence=px.colors.qualitative.Set2
                                )
                                fig_usia.update_traces(textposition='outside')
                                fig_usia = make_chart_transparent(fig_usia)
                                st.plotly_chart(fig_usia, use_container_width=True, key=f"chart_usia_{idx}")

                            with col_chart2:
                                st.markdown("#### Kelompok Gender")
                                df_gender = df['Jenis Kelamin'].value_counts().reset_index()
                                df_gender.columns = ['Jenis Kelamin', 'Jumlah']
                                fig_gender = px.pie(
                                    df_gender, names='Jenis Kelamin', values='Jumlah', 
                                    hole=0.4, color_discrete_sequence=px.colors.qualitative.Set3
                                )
                                fig_gender = make_chart_transparent(fig_gender)
                                st.plotly_chart(fig_gender, use_container_width=True, key=f"chart_gender_{idx}")

                            st.markdown("#### Kelompok Pekerjaan")
                            df_job = df['Pekerjaan'].value_counts().reset_index()
                            df_job.columns = ['Pekerjaan', 'Jumlah']
                            fig_job = px.pie(df_job, names='Pekerjaan', values='Jumlah', hole=0.4)
                            fig_job = make_chart_transparent(fig_job)
                            st.plotly_chart(fig_job, use_container_width=True, key=f"chart_job_{idx}")

                            st.divider()
                            st.subheader("Tabel Data & Download")
                            st.dataframe(df, use_container_width=True)
                            
                            st.download_button(
                                label=f"Unduh File CSV Data ({selected_rt})",
                                data=df.to_csv(index=False),
                                file_name=f"Data_Penduduk_{selected_rt.replace(' / ', '_').replace(' ', '_')}.csv",
                                mime="text/csv",
                                key=f"dl_btn_{idx}"
                            )
                        else:
                            st.warning(f"Belum ada data warga terdaftar untuk **{selected_rt}**.")
            else:
                st.info("Belum ada data warga yang tersimpan.")
        else:
            st.info("Database belum dibuat. Silakan input data warga terlebih dahulu.")

    # TAB 4: KELOLA & EDIT DATA (MUTASI / MENINGGAL / PINDAH)
    with tab4:
        st.subheader("⚙️ Kelola, Edit & Hapus Data Warga")
        st.caption("Fitur untuk memperbarui data warga (misal: pecah KK karena menikah) atau menghapus data (misal: meninggal / pindah domisili).")

        if os.path.exists(FILE_DATABASE):
            try:
                df_edit = pd.read_csv(FILE_DATABASE, dtype={'No KK': str, 'NIK': str}, on_bad_lines='skip')
            except Exception:
                df_edit = pd.DataFrame(columns=KOLOM_STANDAR)

            if not df_edit.empty:
                # 1. Pilih Warga berdasarkan NIK atau Nama
                daftar_warga = [f"{row['NIK']} - {row['Nama']} ({row['RT/RW']})" for _, row in df_edit.iterrows()]
                pilihan_warga = st.selectbox("🔍 Cari Warga (Ketik NIK atau Nama):", options=daftar_warga)

                if pilihan_warga:
                    nik_terpilih = pilihan_warga.split(" - ")[0]
                    idx_warga = df_edit[df_edit['NIK'] == nik_terpilih].index[0]
                    data_warga = df_edit.loc[idx_warga]

                    st.markdown("---")
                    
                    col_act1, col_act2 = st.columns(2)

                    # OPSION 1: EDIT DATA (Misal Pecah KK / Pindah Status)
                    with col_act1:
                        st.markdown("#### ✏️ Edit Data / Pecah KK")
                        with st.form("form_edit_warga"):
                            e_no_kk = st.text_input("No. KK Baru/Lama", value=str(data_warga['No KK']))
                            e_nama = st.text_input("Nama Lengkap", value=str(data_warga['Nama']))
                            e_rt = st.selectbox("RT/RW", ["RT 26 / Derpoyudan", "RT 27 / Derpoyudan", "RT 28 / Derpoyudan", "RT 29 / Derpoyudan"], 
                                                index=["RT 26 / Derpoyudan", "RT 27 / Derpoyudan", "RT 28 / Derpoyudan", "RT 29 / Derpoyudan"].index(data_warga['RT/RW']) if data_warga['RT/RW'] in ["RT 26 / Derpoyudan", "RT 27 / Derpoyudan", "RT 28 / Derpoyudan", "RT 29 / Derpoyudan"] else 0)
                            e_shdk = st.selectbox("SHDK", ["Kepala Keluarga", "Suami", "Istri", "Anak"], 
                                                  index=["Kepala Keluarga", "Suami", "Istri", "Anak"].index(data_warga['SHDK']) if data_warga['SHDK'] in ["Kepala Keluarga", "Suami", "Istri", "Anak"] else 0)
                            e_status_kawin = st.selectbox("Status Perkawinan", ["Belum Kawin", "Kawin", "Cerai Hidup", "Cerai Mati"], 
                                                         index=["Belum Kawin", "Kawin", "Cerai Hidup", "Cerai Mati"].index(data_warga['Status Perkawinan']) if data_warga['Status Perkawinan'] in ["Belum Kawin", "Kawin", "Cerai Hidup", "Cerai Mati"] else 0)
                            e_pekerjaan = st.selectbox("Pekerjaan Utama", [
                                "Petani/Peternak", "Buruh", "PNS/TNI/Polri", "Karyawan Swasta", "Wiraswasta", "Ibu Rumah Tangga", "Pelajar/Mahasiswa", "Belum/Tidak Bekerja"
                            ], index=["Petani/Peternak", "Buruh", "PNS/TNI/Polri", "Karyawan Swasta", "Wiraswasta", "Ibu Rumah Tangga", "Pelajar/Mahasiswa", "Belum/Tidak Bekerja"].index(data_warga['Pekerjaan']) if data_warga['Pekerjaan'] in ["Petani/Peternak", "Buruh", "PNS/TNI/Polri", "Karyawan Swasta", "Wiraswasta", "Ibu Rumah Tangga", "Pelajar/Mahasiswa", "Belum/Tidak Bekerja"] else 0)

                            btn_simpan_edit = st.form_submit_button("💾 Simpan Perubahan Data", type="primary", use_container_width=True)

                            if btn_simpan_edit:
                                df_edit.at[idx_warga, 'No KK'] = e_no_kk
                                df_edit.at[idx_warga, 'Nama'] = e_nama
                                df_edit.at[idx_warga, 'RT/RW'] = e_rt
                                df_edit.at[idx_warga, 'SHDK'] = e_shdk
                                df_edit.at[idx_warga, 'Status Kawin'] = e_status_kawin
                                df_edit.at[idx_warga, 'Pekerjaan'] = e_pekerjaan
                                
                                df_edit.to_csv(FILE_DATABASE, index=False)
                                st.success(f"✅ Data {e_nama} berhasil diperbarui!")
                                st.rerun()

                    # OPSION 2: HAPUS DATA (Meninggal / Pindah Out)
                    with col_act2:
                        st.markdown("#### 🗑️ Hapus Data (Meninggal / Pindah Out)")
                        st.warning(f"Menghapus data **{data_warga['Nama']}** (NIK: {data_warga['NIK']}) akan menghilangkan data ini secara permanen dari database & statistik.")
                        
                        alasan_hapus = st.radio("Alasan Penghapusan:", ["Warga Meninggal Dunia", "Pindah Domisili Out", "Salah Input Data"])
                        
                        if st.button("❌ Konfirmasi Hapus Data Warga", type="primary", use_container_width=True):
                            df_edit = df_edit.drop(idx_warga)
                            df_edit.to_csv(FILE_DATABASE, index=False)
                            st.success(f"🗑️ Data {data_warga['Nama']} telah dihapus karena '{alasan_hapus}'.")
                            st.rerun()
            else:
                st.info("Belum ada data warga di database.")
        else:
            st.info("Database belum dibuat.")
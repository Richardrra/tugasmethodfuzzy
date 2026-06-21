import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

# Konfigurasi Halaman
st.set_page_config(page_title="Sistem Penilaian Mahasiswa - Fuzzy Logic", layout="wide")

# --- STYLE CSS CUSTOM ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    h1, h2, h3 {
        color: #2c3e50;
    }
    </style>
    """, unsafe_allow_html=True)

# --- FUNGSI KEANGGOTAAN (MEMBERSHIP FUNCTIONS) ---
def fuzzifikasi_rendah(x):
    if x <= 40:
        return 1.0
    elif 40 < x < 60:
        return (60 - x) / (60 - 40)
    else:
        return 0.0

def fuzzifikasi_sedang(x):
    if x <= 40 or x >= 80:
        return 0.0
    elif 40 < x <= 60:
        return (x - 40) / (60 - 40)
    elif 60 < x < 80:
        return (80 - x) / (80 - 60)
    else:
        return 0.0

def fuzzifikasi_tinggi(x):
    if x <= 60:
        return 0.0
    elif 60 < x < 80:
        return (x - 60) / (80 - 60)
    else:
        return 1.0

# --- HEADER ---
st.title("🎓 Tugas Praktikum Logika Fuzzy")
st.subheader("Kasus 1: Penilaian Mahasiswa")
st.info("Aplikasi ini menghitung derajat keanggotaan nilai ujian mahasiswa ke dalam kategori Rendah, Sedang, dan Tinggi.")

# --- SIDEBAR INPUT ---
st.sidebar.header("Input Data")
nilai_input = st.sidebar.slider("Masukkan Nilai Ujian:", 0, 100, 65)

# --- PERHITUNGAN ---
mu_rendah = fuzzifikasi_rendah(nilai_input)
mu_sedang = fuzzifikasi_sedang(nilai_input)
mu_tinggi = fuzzifikasi_tinggi(nilai_input)

# Tentukan Hasil Akhir (Dominan)
hasil_label = "Rendah"
max_val = mu_rendah
if mu_sedang > max_val:
    hasil_label = "Sedang"
    max_val = mu_sedang
if mu_tinggi > max_val:
    hasil_label = "Tinggi"
    max_val = mu_tinggi

# --- LAYOUT UTAMA ---
col1, col2 = st.columns([3, 2])

with col1:
    st.markdown("### 📈 Grafik Himpunan Fuzzy")
    
    # Plotting
    x = np.linspace(0, 100, 500)
    y_rendah = [fuzzifikasi_rendah(i) for i in x]
    y_sedang = [fuzzifikasi_sedang(i) for i in x]
    y_tinggi = [fuzzifikasi_tinggi(i) for i in x]

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(x, y_rendah, label='Rendah', color='#e74c3c', linewidth=2)
    ax.plot(x, y_sedang, label='Sedang', color='#f1c40f', linewidth=2)
    ax.plot(x, y_tinggi, label='Tinggi', color='#2ecc71', linewidth=2)
    
    # Garis indikator nilai input
    ax.axvline(x=nilai_input, color='black', linestyle='--', alpha=0.5)
    ax.scatter([nilai_input]*3, [mu_rendah, mu_sedang, mu_tinggi], color='black', zorder=5)

    ax.set_title("Fungsi Keanggotaan Nilai Ujian", fontsize=14)
    ax.set_xlabel("Nilai Ujian (Domain 0-100)")
    ax.set_ylabel("Derajat Keanggotaan [μ]")
    ax.legend()
    ax.grid(True, linestyle=':', alpha=0.6)
    
    st.pyplot(fig)

with col2:
    st.markdown("### 🧮 Perhitungan Derajat")
    
    st.metric(label="μ Rendah", value=f"{mu_rendah:.2f}")
    st.metric(label="μ Sedang", value=f"{mu_sedang:.2f}")
    st.metric(label="μ Tinggi", value=f"{mu_tinggi:.2f}")

    st.markdown("---")
    st.markdown("### 💡 Implementasi Hasil")
    
    # Card hasil
    st.success(f"Berdasarkan nilai **{nilai_input}**, kategori nilai mahasiswa cenderung: **{hasil_label.upper()}**")
    
    with st.expander("Lihat Detail Logika"):
        st.write(f"- μ Rendah({nilai_input}) = {mu_rendah:.2f}")
        st.write(f"- μ Sedang({nilai_input}) = {mu_sedang:.2f}")
        st.write(f"- μ Tinggi({nilai_input}) = {mu_tinggi:.2f}")
        st.caption("Hasil diambil dari nilai derajat keanggotaan tertinggi.")

# Footer
st.markdown("---")
st.caption("Dibuat untuk Tugas Praktikum Logika Fuzzy - Implementasi Streamlit")

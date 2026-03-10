import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ================================
# KONFIGURASI
# ================================
st.set_page_config(page_title="Dashboard Analisis Kebutuhan Peserta Didik", layout="wide")

st.title("📊 Dashboard Analisis Kebutuhan Peserta Didik")

# ================================
# LOAD DATA
# ================================
df = pd.read_excel("ANGKET ANALISIS KEBUTUHAN PESERTA DIIDIK.xlsx")

# ambil hanya kolom numerik
data = df.select_dtypes(include=np.number)

# ================================
# KPI
# ================================
jumlah_responden = len(df)
jumlah_pertanyaan = data.shape[1]

col1, col2 = st.columns(2)

col1.metric("👥 Jumlah Responden", jumlah_responden)
col2.metric("📝 Jumlah Pertanyaan", jumlah_pertanyaan)

st.divider()

# ================================
# DISTRIBUSI JAWABAN
# ================================
st.header("Distribusi Jawaban Angket")

fig, ax = plt.subplots()

nilai = data.values.flatten()

ax.hist(nilai, bins=5)

ax.set_xlabel("Skor Jawaban")
ax.set_ylabel("Frekuensi")

st.pyplot(fig)

st.divider()

# ================================
# RATA-RATA INDIKATOR
# ================================
st.header("Rata-rata Setiap Indikator")

mean_indikator = data.mean()

fig2, ax2 = plt.subplots(figsize=(10,4))

ax2.bar(mean_indikator.index.astype(str), mean_indikator.values)

ax2.set_ylabel("Rata-rata Skor")

plt.xticks(rotation=90)

st.pyplot(fig2)

st.dataframe(mean_indikator)

st.divider()

# ================================
# PERSENTASE KEBUTUHAN
# ================================
st.header("Persentase Tingkat Kebutuhan")

persentase = (mean_indikator / 5) * 100

fig3, ax3 = plt.subplots()

ax3.bar(persentase.index.astype(str), persentase.values)

ax3.set_ylabel("Persentase (%)")

plt.xticks(rotation=90)

st.pyplot(fig3)

st.dataframe(persentase)

st.divider()

# ================================
# PRIORITAS KEBUTUHAN
# ================================
st.header("Prioritas Kebutuhan Peserta Didik")

prioritas = persentase.sort_values(ascending=False)

st.dataframe(prioritas)

fig4, ax4 = plt.subplots()

prioritas.plot(kind="bar", ax=ax4)

ax4.set_ylabel("Persentase Kebutuhan")

st.pyplot(fig4)

st.success("Analisis kebutuhan berhasil ditampilkan")
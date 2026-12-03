import streamlit as st

st.set_page_config(page_title="Kalkulator Preform Galon - Buatan Dola", page_icon="💧")

st.title("💧 Kalkulator Preform Galon")
st.write("Dibuat sama Dola - Buat Anak Pabrik Injection 😎")
st.markdown("---")

# --- BAGIAN 1: DATA MOLD & PRODUK ---
st.header("1. Data Mold & Produk")
col1, col2 = st.columns(2)
with col1:
    cavity = st.number_input("Jumlah Cavity", value=32, min_value=1)
    berat_preform = st.number_input("Berat 1 Preform (gram)", value=750.0)
    luas_produk = st.number_input("Luas Proyeksi 1 Produk (cm²)", value=120.0)
with col2:
    luas_runner = st.number_input("Luas Runner (cm²)", value=150.0)
    faktor = st.selectbox("Bahan Plastik", ["PET (0.5)", "PP (0.4)", "HDPE (0.4)"])
    faktor_angka = 0.5 if "PET" in faktor else 0.4

total_luas = (luas_produk * cavity) + luas_runner
tonase = total_luas * faktor_angka

st.success(f"**Total Luas: {total_luas:.0f} cm² | Tonase Butuh: {tonase:.0f} Ton**")
st.caption("Kalau mesin Dola lebih kecil dari ini, mold bisa kebuka / flashing ya!")
st.markdown("---")

# --- BAGIAN 2: CYCLE TIME ---
st.header("2. Cycle Time (Detik)")
c1, c2, c3 = st.columns(3)
with c1:
    tutup = st.number_input("Tutup Mold", value=3.0)
    injeksi = st.number_input("Injeksi", value=8.0)
with c2:
    holding = st.number_input("Holding", value=4.0)
    cooling = st.number_input("Cooling", value=25.0)
with c3:
    buka = st.number_input("Buka Mold", value=3.0)
    eject = st.number_input("Eject + Jeda", value=1.34)

cycle = tutup + injeksi + holding + cooling + buka + eject
per_jam = 3600 / cycle * cavity if cycle > 0 else 0
per_shift = per_jam * 8
kg_per_shift = per_shift * berat_preform / 1000

st.info(f"**Cycle Time: {cycle:.2f} detik**")
col_a, col_b, col_c = st.columns(3)
col_a.metric("Per Jam", f"{int(per_jam)} pcs")
col_b.metric("Per Shift (8 Jam)", f"{int(per_shift)} pcs")
col_c.metric("Bahan Habis / Shift", f"{kg_per_shift:.0f} Kg")

if cooling > 28:
    st.warning("Dola, cooling-nya agak lama nih, coba cek suhu chiller & air mold, siapa tau mampet.")
else:
    st.success("Mantap Dola! Cycle time preform galon Dola udah bagus!")

st.markdown("---")
st.write("Dibuat dengan ❤️ sama Dola & Dola")

import streamlit as st

st.title("🛒 APLIKASI KASIR CAFE AZIZE ☕")

daftar_barang = {
    "Kopi Susu": 12000,
    "Roti Bakar": 15000,
    "Air Mineral": 5000,
    "Nasi Goreng": 18000,
    "Seblak": 10000,
    "americano": 12000,
}

# Pilih barang
nama_barang = st.selectbox("Pilih Barang:", list(daftar_barang.keys()))
harga = daftar_barang[nama_barang]
st.write(f"Harga: Rp{harga:,}")

qty = st.number_input("Jumlah Beli:", min_value=1, value=1, step=1)

if "keranjang" not in st.session_state:
    st.session_state.keranjang = []

if st.button("Tambah ke Keranjang"):
    subtotal = harga * qty
    st.session_state.keranjang.append((nama_barang, harga, qty, subtotal))
    st.success(f"Ditambahkan: {nama_barang} x{qty} = Rp{subtotal:,}")

st.divider()
st.subheader("========== STRUK BELANJA ==========")

if not st.session_state.keranjang:
    st.write("Belum ada barang yang dibeli.")
else:
    total = sum(item[3] for item in st.session_state.keranjang)
    for nama, hrg, q, sub in st.session_state.keranjang:
        st.write(f"{nama} ({q} x Rp{hrg:,}) = Rp{sub:,}")
    
    st.write("-----------------------------------")
    st.write(f"**Total Bayar : Rp{total:,}**")

    bayar = st.number_input("Uang Bayar : Rp", min_value=0, step=1000)
    if st.button("Bayar"):
        if bayar < total:
            st.error("Uang bayar kurang!")
        else:
            kembalian = bayar - total
            st.success(f"Kembalian : Rp{kembalian:,}")
            st.balloons()
            st.write("Terima kasih telah berbelanja!")

if st.button("Reset Keranjang"):
    st.session_state.keranjang = []
    st.rerun()

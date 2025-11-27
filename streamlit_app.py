import streamlit as st

st.title("Kalkulator Pembagian")

# Input angka
angka1 = st.number_input("Masukkan angka pertama", value=0.0)
angka2 = st.number_input("Masukkan angka kedua", value=1.0)

# Tombol hitung
if st.button("Hitung Pembagian"):
    if angka2 == 0:
        st.error("Error: Tidak bisa membagi dengan nol!")
    else:
        hasil = angka1 / angka2
        st.success(f"Hasil: {hasil}")

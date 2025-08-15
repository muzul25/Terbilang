import streamlit as st

# Fungsi konversi angka ke terbilang (Indonesia)
def angka_ke_terbilang(n):
    satuan = ["", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas"]

    def terbilang(x):
        x = int(x)
        if x < 12:
            return satuan[x]
        elif x < 20:
            return terbilang(x - 10) + " belas"
        elif x < 100:
            return terbilang(x // 10) + " puluh " + terbilang(x % 10)
        elif x < 200:
            return "seratus " + terbilang(x - 100)
        elif x < 1000:
            return terbilang(x // 100) + " ratus " + terbilang(x % 100)
        elif x < 2000:
            return "seribu " + terbilang(x - 1000)
        elif x < 1000000:
            return terbilang(x // 1000) + " ribu " + terbilang(x % 1000)
        elif x < 1000000000:
            return terbilang(x // 1000000) + " juta " + terbilang(x % 1000000)
        elif x < 1000000000000:
            return terbilang(x // 1000000000) + " miliar " + terbilang(x % 1000000000)
        else:
            return terbilang(x // 1000000000000) + " triliun " + terbilang(x % 1000000000000)

    return terbilang(n).strip() + " rupiah"

# Konfigurasi halaman
st.set_page_config(page_title="Konversi Angka ke Terbilang", page_icon="💰")
st.title("💰 Konversi Rupiah ke Terbilang")

# Input angka
angka = st.number_input("Masukkan angka rupiah:", min_value=0, value=0, step=1000, format="%d")

# Proses jika angka > 0
if angka > 0:
    st.subheader("Hasil Terbilang:")
    st.write(angka_ke_terbilang(angka))

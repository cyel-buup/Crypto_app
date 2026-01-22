import streamlit as st
from cipher import encrypt, decrypt

st.set_page_config("Enigma-like Cipher", layout="centered")
st.title("🔐 Enigma-like Alphanumeric Cipher")

mode = st.radio("Mode", ["Enkripsi", "Dekripsi"])
text = st.text_area("Teks")
key = st.text_input("Key", type="password")

if st.button("Proses"):
    if not text or not key:
        st.error("Teks dan key wajib diisi")
    else:
        try:
            if mode == "Enkripsi":
                result = encrypt(text, key)
            else:
                result = decrypt(text, key)

            st.success("Berhasil")
            st.text_area("Hasil", result, height=150)

        except Exception as e:
            st.error(str(e))

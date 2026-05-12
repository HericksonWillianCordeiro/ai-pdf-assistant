import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("📄 AI PDF Assistant")

uploaded_file = st.file_uploader("Envie seu PDF")

if uploaded_file:

    files = {"file": uploaded_file.getvalue()}

    res = requests.post(f"{API_URL}/upload", files=files)

    st.success("PDF enviado e processado!")

question = st.text_input("Pergunte sobre o documento")

if st.button("Perguntar"):

    response = requests.post(
        f"{API_URL}/ask",
        json={"question": question}
    )

    st.write(response.json()["answer"])
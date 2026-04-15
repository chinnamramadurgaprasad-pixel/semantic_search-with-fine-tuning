import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/api"

st.title("Semantic Search Engine")

query = st.text_input("Enter search query")

if st.button("Search"):
    res = requests.get(f"{API_URL}/search/?q={query}")
    data = res.json()

    for item in data:
        st.write(f"### {item['title']}")
        st.write(item["content"])
        st.write(f"Score: {item['score']}")
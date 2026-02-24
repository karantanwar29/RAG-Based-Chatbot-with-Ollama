import streamlit as st
import requests

st.title("RAG Chatbot")

query = st.text_input("Ask something")

if st.button("Submit"):
    response = requests.post(
        "http://127.0.0.1:8000/ask",
        json={"question": query}
    )
    st.write(response.json()["answer"])
import streamlit as st
import requests

API_URL = "http://localhost:8000"

st.title("📄 RAG PDF Bot")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {
        "file": uploaded_file.getvalue()
    }

    response = requests.post(
        f"{API_URL}/index",
        files={
            "file": (
                uploaded_file.name,
                uploaded_file,
                "application/pdf"
            )
        }
    )

    if response.status_code == 200:
        st.success(response.json()["message"])
    else:
        st.error(response.json()["detail"])

question = st.text_input("Ask question")

if st.button("Search"):

    response = requests.post(
        f"{API_URL}/search",
        json={
            "question": question
        }
    )
    answer = response.json()["answer"]

    st.markdown("### 📖 Answer")

    st.markdown(
        f"""
        <div style="
            padding:20px;
            border-radius:10px;
            border:1px solid #d1d5db;
            background-color:#f8fafc;
            margin-top:10px;
            font-size:16px;
            line-height:1.6;
        ">
            {answer}
        </div>
        """,
        unsafe_allow_html=True
    )
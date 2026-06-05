import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from core.rag import create_rag
from services.qa import ask_question
from utils.file import save_file


st.set_page_config(page_title="PDF Assistant", layout="wide")

st.title("📄 AI PDF Assistant")

# 🔹 Session state
if "retriever" not in st.session_state:
    st.session_state.retriever = None

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None

if "messages" not in st.session_state:
    st.session_state.messages = []

# 🔹 Sidebar
with st.sidebar:
    st.header("📂 Upload PDF")

    uploaded_file = st.file_uploader("Choose a PDF", type="pdf")

    if uploaded_file:
        file_path = save_file(uploaded_file)

        if st.session_state.pdf_name != uploaded_file.name:
            st.session_state.retriever = create_rag(file_path)
            st.session_state.pdf_name = uploaded_file.name
            st.session_state.messages = []

            st.success("PDF ready ✅")

    if st.button("🧹 Clear Chat"):
        st.session_state.messages = []

# 🔹 Chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# 🔹 Chat input
if st.session_state.retriever:
    query = st.chat_input("Ask something about your PDF...")

    if query:
        st.session_state.messages.append({"role": "user", "content": query})
        st.chat_message("user").write(query)

        answer = ask_question(st.session_state.retriever, query)

        st.session_state.messages.append({"role": "assistant", "content": answer})
        st.chat_message("assistant").write(answer)

else:
    st.info("👈 Upload a PDF to start")
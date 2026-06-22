import sys
import os

PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

import streamlit as st
import time

from backend.chatbot import ask_ai
from backend.pdf_processor import extract_pdf_text
from backend.database import (
    init_db,
    save_message,
    load_messages
)

init_db()

st.set_page_config(
    page_title="AI Learning Assistant",
    page_icon="🤖",
    layout="wide"
)

CSS_PATH = os.path.join(
    os.path.dirname(__file__),
    "styles.css"
)

with open(CSS_PATH, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.markdown("""
<h1 class='main-title'>🤖 AI Learning Assistant</h1>
<p class='sub-title'>Neural Intelligence System Online</p>
""", unsafe_allow_html=True)

st.sidebar.title("📚 PDF Assistant")

uploaded_pdf = st.sidebar.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

pdf_text = ""

if uploaded_pdf:
    pdf_text = extract_pdf_text(uploaded_pdf)
    st.sidebar.success("PDF Loaded")

for role, message in load_messages():
    with st.chat_message(role):
        st.markdown(message)

prompt = st.chat_input("Ask anything...")

if prompt:

    save_message("user", prompt)

    with st.chat_message("user"):
        st.markdown(prompt)

    final_prompt = prompt

    if pdf_text:
        final_prompt = f"""
Use the document below.

DOCUMENT:
{pdf_text}

QUESTION:
{prompt}
"""

    answer = ask_ai(final_prompt)

    save_message("assistant", answer)

    with st.chat_message("assistant"):

        placeholder = st.empty()
        typed = ""

        for word in answer.split():
            typed += word + " "
            placeholder.markdown(typed)
            time.sleep(0.02)
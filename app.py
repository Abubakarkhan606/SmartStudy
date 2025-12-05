import streamlit as st
from text_extractor import extract_text
from rag_pipeline import process_document, answer_query
import os

# Ensure upload directory exists
UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# Track uploaded files in session
if "uploaded_docs" not in st.session_state:
    st.session_state.uploaded_docs = []

st.set_page_config(layout="wide")

# Create a single-column layout for the title
col1, _ = st.columns([3, 1])  # Makes the first column wider

with col1:
    st.markdown(
        """
        <h1 style='text-align: left; font-size: 48px; margin-bottom: 40px;'>
            SmartStudy - Document Driven Q&A System
        </h1>
        <hr>
        """,
        unsafe_allow_html=True
    )

# ---------------- SIDEBAR: Files Uploaded *This Session* ---------------- #
st.sidebar.header("Uploaded Documents")

if st.session_state.uploaded_docs:
    for name in st.session_state.uploaded_docs:
        st.sidebar.write("- " + name)
else:
    st.sidebar.info("No files uploaded in this session.")

# ---------------- FILE UPLOAD ---------------- #
uploaded = st.file_uploader("Upload PDF, DOCX, or TXT", type=["pdf", "docx", "txt"])

if uploaded:
    file_path = os.path.join(UPLOAD_DIR, uploaded.name)
    with open(file_path, "wb") as f:
        f.write(uploaded.getbuffer())

    # Add to session tracking (only once)
    if uploaded.name not in st.session_state.uploaded_docs:
        st.session_state.uploaded_docs.append(uploaded.name)

    st.success("File uploaded successfully!")

    text = extract_text(file_path)
    
    st.write("### Extracted Text Preview:")
    st.text(text[:200])

    if st.button("Add to VectorDB"):
        count = process_document(text)
        st.success(f"Document processed and stored!")

# ---------------- QUERY SECTION ---------------- #
st.header("Ask a Question:")
query = st.text_input("Your question")

if query:
    answer, ctx = answer_query(query)

    st.subheader("Answer:")
    st.write(answer)

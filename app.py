import streamlit as st
from text_extractor import extract_text
from rag_pipeline import process_document, answer_query
import os

# Ensure upload directory exists
os.makedirs("uploads", exist_ok=True)

st.title("📄 Local RAG System with Streamlit + Ollama")

uploaded = st.file_uploader("Upload PDF, DOCX, or TXT", type=["pdf", "docx", "txt"])

# ---------------- UPLOAD FILE ---------------- #
if uploaded:
    file_path = os.path.join("uploads", uploaded.name)
    with open(file_path, "wb") as f:
        f.write(uploaded.getbuffer())

    st.success("File uploaded successfully!")

    text = extract_text(file_path)
    st.write("### Extracted Text Preview:")
    st.text(text[:200])

    if st.button("Add to VectorDB"):
        count = process_document(text)
        st.success(f"Document processed and stored as {count} chunks!")

# ---------------- QUERY ---------------- #
st.header("Ask a Question:")
query = st.text_input("Your question")

if query:
    answer, ctx = answer_query(query)

    st.subheader("Answer:")
    st.write(answer)

    st.subheader("Retrieved Context:")
    for c in ctx:
        st.info(c)

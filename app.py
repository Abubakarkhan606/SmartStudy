import streamlit as st
from rag_pipeline import extract_text, process_document, answer_query
import os

st.title("📄 Local RAG Question Answering System")

uploaded = st.file_uploader("Upload document", type=["pdf", "docx", "txt"])

if uploaded:
    file_path = os.path.join("uploads", uploaded.name)
    with open(file_path, "wb") as f:
        f.write(uploaded.getbuffer())

    st.success("File uploaded!")

    text = extract_text(file_path)
    st.write("Extracted text preview:")
    st.text(text[:1000])

    if st.button("Add to Vector DB"):
        count = process_document(text)
        st.success(f"Indexed {count} chunks into VectorDB")

st.header("Ask a Question")
query = st.text_input("Enter your question")

if query:
    answer, docs = answer_query(query)
    st.subheader("Answer:")
    st.write(answer)

    st.subheader("Retrieved Context:")
    for d in docs:
        st.info(d)

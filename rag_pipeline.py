# rag_pipeline.py
import pypdf
import docx
import os

def extract_text(file_path):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        reader = pypdf.PdfReader(file_path)
        return "\n".join([page.extract_text() for page in reader.pages])

    elif ext == ".docx":
        doc = docx.Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])

    elif ext == ".txt":
        return open(file_path, "r", encoding="utf-8").read()

    else:
        return "Unsupported file format"

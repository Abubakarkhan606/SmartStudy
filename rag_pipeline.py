from vectordb import add_to_db, query_db
from embedder import embed
from llm import ask_llm
from uuid import uuid4

def chunk_text(text, max_chars=1000):
    chunks = []
    temp = ""

    for line in text.split("\n"):
        if len(temp) + len(line) < max_chars:
            temp += line + "\n"
        else:
            chunks.append(temp)
            temp = line + "\n"

    if temp:
        chunks.append(temp)

    return chunks

def process_document(text):
    chunks = chunk_text(text)

    docs = []
    ids = []

    for chunk in chunks:
        if len(chunk.strip()) > 20:
            docs.append(chunk)
            ids.append(str(uuid4()))

    add_to_db(docs, ids)
    return len(docs)

def answer_query(query):
    retrieved = query_db(query)
    context = "\n\n".join(retrieved)
    answer = ask_llm(query, context)
    return answer, retrieved

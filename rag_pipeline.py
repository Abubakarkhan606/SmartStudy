from vectordb import insert_embedding, query_db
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

    count = 0
    for chunk in chunks:
        clean_chunk = chunk.strip()
        if len(clean_chunk) < 20:
            continue

        doc_id = str(uuid4())
        emb = embed(clean_chunk)

        # NEW: uses insert_embedding instead of add_to_db
        insert_embedding(doc_id, clean_chunk, emb)
        count += 1

    return count


def answer_query(query):
    # NEW: embed query first
    query_embedding = embed(query)

    # NEW: query DB using (query_text, query_embedding)
    retrieved_docs = query_db(query, query_embedding)

    context = "\n\n".join(retrieved_docs)

    answer = ask_llm(query, context)

    return answer, retrieved_docs

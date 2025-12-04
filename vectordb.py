# vectordb.py
import chromadb
from chromadb.config import Settings

client = chromadb.Client(Settings(chroma_db_impl="duckdb+parquet",
                                  persist_directory="db"))

collection = client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}
)

def add_to_db(docs, ids):
    collection.add(documents=docs, ids=ids)

def query_db(query, n=3):
    results = collection.query(query_texts=[query], n_results=n)
    return results['documents'][0]

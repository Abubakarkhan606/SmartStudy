# vectordb.py
from chromadb import PersistentClient

DB_DIR = "./db"  # Local folder where vector DB will be saved

# Initialize persistent vector store
chroma = PersistentClient(path=DB_DIR)

# Load or create collection
def get_vector_db():
    collection = chroma.get_or_create_collection(
        name="smartstudy",
        metadata={"hnsw:space": "cosine"}
    )
    return collection


def insert_embedding(doc_id, text, embedding):
    collection = get_vector_db()
    collection.upsert(
        documents=[text],
        embeddings=[embedding],
        ids=[doc_id],
    )


def query_db(query_text, query_embedding, n=5):
    collection = get_vector_db()
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n
    )
    return results["documents"][0]

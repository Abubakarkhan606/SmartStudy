import chromadb

client = chromadb.Client()

collection = client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"}
)

def add_to_db(docs, ids):
    collection.add(documents=docs, ids=ids)

def query_db(query, n=3):
    res = collection.query(query_texts=[query], n_results=n)
    return res["documents"][0]

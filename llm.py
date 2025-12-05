# llm.py
import requests

def ask_llm(query, context):
    full_prompt = f"""
You are a helpful educator assistant in a RAG system.

Use the context below to answer the user's question.
If the context does not contain enough information, say:
"I don't have enough information from the document to answer this."

Always return a well detailed and fully explained answer. 
Never return JSON or any structured format.

Context:
{context}

Question:
{query}

Answer:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.2:3b", "prompt": full_prompt, "stream": False},
    )

    print(response.json())

    try:
        return response.json()["response"]
    except:
        return "Error: LLM returned an invalid response."

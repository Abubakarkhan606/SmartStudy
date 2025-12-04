# llm.py
import requests
import json

def ask_llm(prompt, context):
    full_prompt = f"""
You are a helpful assistant. Use the CONTEXT to answer the QUESTION.
If the answer is not in the context, say "I don't know."

CONTEXT:
{context}

QUESTION:
{prompt}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3", "prompt": full_prompt, "stream": False}
    )

    return response.json()["response"]

import requests

import requests

def ask_llm(prompt, context):
    full_prompt = f"""
Use the following context to answer the question.
If the answer is not present, say "I don't know."

CONTEXT:
{context}

QUESTION:
{prompt}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.2:3b", "prompt": full_prompt, "stream": False}
    )

    return response.json()["response"]

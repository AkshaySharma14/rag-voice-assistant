import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import requests
from config import OLLAMA_URL
from vector.vector_store import search

memory_store = {}


def get_memory(call_id):
    if call_id not in memory_store:
        memory_store[call_id] = []
    return memory_store[call_id]


def ask_llm(query, context, call_id):
    memory = "\n".join(get_memory(call_id)[-4:])

    prompt = f"""
You are a smart AI voice assistant.

- Speak in natural Hinglish
- Keep answers short and conversational

Context:
{context}

Conversation:
{memory}

User:
{query}

Answer:
"""

    try:
        res = requests.post(
            OLLAMA_URL,
            json={
                "model": "qwen2.5:1.5b",
                "prompt": prompt,
                "stream": False
            },
            timeout=40
        )
        answer = res.json().get("response", "").strip()
    except Exception as e:
        print("LLM ERROR:", e)
        return "Sorry, system error."

    memory_store[call_id].append(f"User: {query}")
    memory_store[call_id].append(f"Bot: {answer}")

    return answer


def process(query, call_id):
    context = search(query)
    return ask_llm(query, context, call_id)
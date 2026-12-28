import os
import re
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL", "http://localhost:11434/v1"),
    api_key=os.getenv("API_KEY", "ollama"),
)

MODEL = os.getenv("MODEL", "qwen3:4b")


def score_chunk(query, chunk_text):
    """Ask the LLM to score how relevant a chunk is to the query (0 to 10)."""
    prompt = f"""
Rate how relevant the passage is to the query on a scale from 0 to 10.
Reply with ONLY a single number (0-10).

Query: {query}

Passage: {chunk_text}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "Reply with only a single number from 0 to 10."},
            {"role": "user", "content": prompt},
        ],
    )

    reply = response.choices[0].message.content.strip()
    match = re.search(r"\d+(\.\d+)?", reply)
    return float(match.group(0)) if match else 0.0


def rerank(query, chunks, top_k=3):
    """Rerank retrieved chunks by LLM relevance score."""
    reranked = []

    for chunk in chunks:
        score = score_chunk(query, chunk["text"])
        reranked.append({
            **chunk,
            "rerank_score": score,
        })

    reranked.sort(key=lambda item: item["rerank_score"], reverse=True)
    return reranked[:top_k]

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

MODEL = "qwen3:4b"


def generate_answer(query, chunks):
    context = "\n\n".join(
        f"[{chunk['source']} | chunk {chunk['chunk_id']}]\n{chunk['text']}"
        for chunk in chunks
    )

    prompt = f"""
Answer the question using ONLY the context below.
If the answer is not in the context, say "I don't know based on the provided context."

Context:
{context}

Question:
{query}
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful RAG assistant."},
            {"role": "user", "content": prompt},
        ],
    )
    return response.choices[0].message.content.strip()

import json
from pathlib import Path
import sqlite3
import numpy as np 
from openai import OpenAI

DATABASE = str(Path(__file__).resolve().parent / "memory.db")

embedding_client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)

# Creates a persistent Database

def create_database():
    connection =  sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT, 
    user_message TEXT,
    assistant_message TEXT,
    embedding TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    ) """)

    connection.commit()
    connection.close()

def search_semantic_memories(fact):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    embedding = create_embedding(fact)

def create_embedding(text):
    response = embedding_client.embeddings.create(
        model="nomic-embed-text",
        input= text
    )
    return response.data[0].embedding

def cosine_similarity(vector1, vector2):
    v1 = np.array(vector1)
    v2 = np.array(vector2)

    return np.dot(v1, v2)/(
        np.linalg.norm(v1) * np.linalg.norm(v2)
    )

def save_memory(user_message, assistant_message):
    text = user_message + "\n" + assistant_message

    embedding = create_embedding(text)

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO memories
        (user_message, assistant_message, embedding)
        VALUES (?, ?, ?)
        """,
        (user_message, assistant_message, json.dumps(embedding)),
    )

    connection.commit()
    connection.close()

def search_semantic_memories(
    query,
    top_key=3,
    threshold=0.60
):
    query_embedding = create_embedding(query)

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()
    cursor.execute("SELECT user_message, assistant_message, embedding FROM memories")
    rows = cursor.fetchall()
    connection.close()

    results = []
    for user_message, assistant_message, embedding_json in rows:
        memory_embedding = json.loads(embedding_json)
        score = cosine_similarity(query_embedding, memory_embedding)
        if score >= threshold:
            results.append({
                "score": score,
                "user_message": user_message,
                "assistant_message": assistant_message,
            })

    results.sort(key=lambda item: item["score"], reverse=True)
    return results[:top_key]


if __name__ == "__main__":
    create_database()
    save_memory("What is my favorite language?", "Your favorite language is Python.")
    save_memory("Where do I live?", "You live in India.")

    results = search_semantic_memories("Which programming language do I like?")
    print("Search Results:")
    for item in results:
        print(f"Score: {item['score']:.2f}")
        print("User:", item["user_message"])
        print("Assistant:", item["assistant_message"])
        print("-" * 30)

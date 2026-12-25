from openai import OpenAI
from dotenv import load_dotenv
import os
from retriver import load_documents
from similarity import cosine_similarity

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)

documents = load_documents()

def create_embedding(content):
    embedding = client.embeddings.create(
        model="nomic-embed-text",
        input=content,
    ).data[0].embedding
    return embedding

print("Loaded documents:", list(documents.keys()))
if documents:
    first_name = next(iter(documents))
    sample_embedding = create_embedding(documents[first_name])
    print(f"Embedding length for {first_name}:", len(sample_embedding))
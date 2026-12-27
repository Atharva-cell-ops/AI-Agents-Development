from openai import OpenAI
from similarity import cosine_similarity
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)

response1 = client.embeddings.create(
    model="nomic-embed-text",
    input="Python is a programming language",
)

response2 = client.embeddings.create(
    model="nomic-embed-text",
    input="Python is used for coding and software development",
)

embedding1 = response1.data[0].embedding
embedding2 = response2.data[0].embedding

score = cosine_similarity(embedding1, embedding2)

print(type(embedding1))
print(len(embedding1))
print("Similarity score:", score)
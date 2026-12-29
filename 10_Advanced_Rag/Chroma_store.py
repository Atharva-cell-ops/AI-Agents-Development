from pathlib import Path
import chromadb

DB_PATH = str(Path(__file__).resolve().parent / "chroma_db")

client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_or_create_collection(name="documents")


def add_chunks(chunks):
    documents = []
    embeddings = []
    ids = []
    metadatas = []

    for chunk in chunks:
        documents.append(chunk["text"])
        embeddings.append(chunk["embedding"])
        ids.append(f"{chunk['source']}_{chunk['chunk_id']}")
        metadatas.append({
            "source": chunk["source"],
            "chunk_id": chunk["chunk_id"],
        })

    if documents:
        collection.upsert(
            documents=documents,
            embeddings=embeddings,
            ids=ids,
            metadatas=metadatas,
        )


def search_chunks(query_embedding, top_k=3):
    return collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
    )

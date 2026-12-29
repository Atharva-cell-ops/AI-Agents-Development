from chunker import create_chunk
from Retriever import keyword_score
from Reranking import rerank
from embedding import (
    embed_chunks,
    create_embedding,
)
from Chroma_store import (
    add_chunks,
    search_chunks as chroma_search,
)


def build_rag(text, source):
    chunks = create_chunk(
        text,
        source=source,
        chunk_size=200,
        overlap=50,
    )
    embedded_chunks = embed_chunks(chunks)
    add_chunks(embedded_chunks)
    return embedded_chunks


def retrieve(query, top_k=5):
    query_embedding = create_embedding(query)
    semantic_results = chroma_search(query_embedding, top_k=top_k)

    candidates = []
    documents = semantic_results["documents"][0]
    metadatas = semantic_results["metadatas"][0]
    distances = semantic_results["distances"][0]

    for i in range(len(documents)):
        text = documents[i]
        metadata = metadatas[i]
        distance = distances[i]
        semantic = 1 / (1 + distance)
        kw = keyword_score(query, text)
        final_score = (0.7 * semantic) + (0.3 * kw)

        candidates.append({
            "text": text,
            "source": metadata["source"],
            "chunk_id": metadata["chunk_id"],
            "semantic_score": semantic,
            "keyword_score": kw,
            "final_score": final_score,
        })

    candidates.sort(key=lambda item: item["final_score"], reverse=True)
    return rerank(query, candidates, top_k=top_k)

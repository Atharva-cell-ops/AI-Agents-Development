from pathlib import Path

from chunker import create_chunk
from embedding import embed_chunks
from Retriever import semantic_search, hybrid_search
from Reranking import rerank

docs_folder = Path(__file__).resolve().parent.parent / "05_RAG"

all_chunks = []
for file in docs_folder.glob("*.txt"):
    text = file.read_text(encoding="utf-8")
    all_chunks.extend(create_chunk(text, source=file.name, chunk_size=100, overlap=20))

print(f"Created {len(all_chunks)} chunks. Embedding...")
embedded_chunks = embed_chunks(all_chunks)

query = "What is RAG in machine learning? Explain me in Detailed!"

print("\n=== Semantic Search ===")
for item in semantic_search(query, embedded_chunks, top_k=2):
    print(f"[{item['source']} | chunk {item['chunk_id']}] score={item['semantic_score']:.3f}")
    print(item["text"][:120], "...\n")

print("=== Hybrid Search ===")
hybrid_results = hybrid_search(query, embedded_chunks, top_k=3)
for item in hybrid_results:
    print(
        f"[{item['source']} | chunk {item['chunk_id']}] "
        f"final={item['final_score']:.3f} (sem={item['semantic_score']:.3f}, kw={item['keyword_score']:.3f})"
    )
    print(item["text"][:120], "...\n")

print("=== Reranked Results ===")
for item in rerank(query, hybrid_results, top_k=2):
    print(f"[{item['source']} | chunk {item['chunk_id']}] rerank_score={item['rerank_score']:.1f}/10")
    print(item["text"][:120], "...\n")

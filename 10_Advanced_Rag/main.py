from pathlib import Path
from advanced_rag import build_rag, retrieve
from Generate_answer import generate_answer

DOCUMENT_PATH = Path(__file__).resolve().parent.parent / "05_RAG" / "python.txt"


def main():
    text = DOCUMENT_PATH.read_text(encoding="utf-8")
    print("Building RAG knowledge Base...")

    build_rag(text, DOCUMENT_PATH.name)
    print("\nAdvanced RAG")

    while True:
        query = input("\nYou : ").strip()
        if query.lower() in {"exit", "quit"}:
            break

        results = retrieve(query, top_k=5)
        print("\nRetrieved Sources:")
        for result in results:
            print(f"- {result['source']} (chunk {result['chunk_id']})")

        answer = generate_answer(query, results)
        print("\nAnswer:")
        print(answer)


if __name__ == "__main__":
    main()

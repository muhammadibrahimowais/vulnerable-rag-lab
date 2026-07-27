"""Query the RAG pipeline.

Embeds a user question, retrieves the most similar chunks from
ChromaDB, and asks the local LLM to answer using only those chunks.
"""

import sys

import chromadb
import ollama
from sentence_transformers import SentenceTransformer

DB_DIR = "chroma_db"
COLLECTION_NAME = "documents"
EMBEDDING_MODEL = "all-MiniLM-L6-v2"
LLM_MODEL = "llama3.2:3b"
TOP_K = 3

SYSTEM_PROMPT = (
    "You are a helpful assistant for Acme Corp. "
    "Answer the user's question using only the provided context. "
    "If the answer is not in the context, say you don't know."
)


def retrieve(question: str, collection, model) -> list[str]:
    """Embed the question and return the top-k most similar chunks."""
    query_embedding = model.encode([question]).tolist()
    results = collection.query(
        query_embeddings=query_embedding,
        n_results=TOP_K,
    )
    return results["documents"][0]


def answer(question: str, context_chunks: list[str]) -> str:
    """Ask the LLM to answer the question using the retrieved context."""
    context = "\n\n".join(context_chunks)
    prompt = f"Context:\n{context}\n\nQuestion: {question}"

    response = ollama.chat(
        model=LLM_MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt},
        ],
    )
    return response["message"]["content"]


def main() -> None:
    if len(sys.argv) < 2:
        print('Usage: python src\\query.py "your question here"')
        return

    question = sys.argv[1]

    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=DB_DIR)
    collection = client.get_collection(COLLECTION_NAME)

    chunks = retrieve(question, collection, model)

    print("\n--- Retrieved context ---")
    for i, chunk in enumerate(chunks, 1):
        print(f"[{i}] {chunk[:100]}...")

    print("\n--- Answer ---")
    print(answer(question, chunks))


if __name__ == "__main__":
    main()
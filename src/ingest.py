"""Document ingestion for the RAG pipeline.

Reads text files, splits them into chunks, embeds each chunk,
and stores the results in a local ChromaDB collection.
"""

from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer

DATA_DIR = Path("data")
DB_DIR = "chroma_db"
COLLECTION_NAME = "documents"
CHUNK_SIZE = 400
CHUNK_OVERLAP = 50

EMBEDDING_MODEL = "all-MiniLM-L6-v2"


def chunk_text(text: str, size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    """Split text into overlapping chunks of roughly `size` characters."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + size
        chunks.append(text[start:end].strip())
        start = end - overlap
    return [c for c in chunks if c]


def main() -> None:
    model = SentenceTransformer(EMBEDDING_MODEL)
    client = chromadb.PersistentClient(path=DB_DIR)

    if COLLECTION_NAME in [c.name for c in client.list_collections()]:
        client.delete_collection(COLLECTION_NAME)
    collection = client.create_collection(COLLECTION_NAME)

    files = sorted(DATA_DIR.glob("*.txt"))
    if not files:
        print(f"No .txt files found in {DATA_DIR}/")
        return

    total_chunks = 0
    for path in files:
        text = path.read_text(encoding="utf-8")
        chunks = chunk_text(text)
        embeddings = model.encode(chunks).tolist()

        collection.add(
            ids=[f"{path.stem}-{i}" for i in range(len(chunks))],
            documents=chunks,
            embeddings=embeddings,
            metadatas=[{"source": path.name} for _ in chunks],
        )
        total_chunks += len(chunks)
        print(f"  {path.name}: {len(chunks)} chunks")

    print(f"\nIngested {len(files)} file(s), {total_chunks} chunks total.")


if __name__ == "__main__":
    main()
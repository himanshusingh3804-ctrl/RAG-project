"""Load documents from data/, chunk them, and store embeddings in ChromaDB."""
from pathlib import Path

import chromadb
from pypdf import PdfReader

import config


def read_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return "\n".join(page.extract_text() or "" for page in PdfReader(path).pages)
    return path.read_text(encoding="utf-8", errors="ignore")


def chunk(text: str, size: int = config.CHUNK_WORDS, overlap: int = config.CHUNK_OVERLAP):
    words = text.split()
    step = size - overlap
    for start in range(0, max(len(words), 1), step):
        piece = " ".join(words[start:start + size])
        if piece:
            yield piece
        if start + size >= len(words):
            break


def get_collection():
    client = chromadb.PersistentClient(path=config.DB_DIR)
    # Uses Chroma's default local embedding model (all-MiniLM-L6-v2)
    return client.get_or_create_collection(config.COLLECTION)


def ingest(data_dir: str = config.DATA_DIR) -> int:
    col = get_collection()
    ids, docs, metas = [], [], []
    for path in sorted(Path(data_dir).rglob("*")):
        if path.suffix.lower() not in {".txt", ".md", ".pdf"}:
            continue
        for i, piece in enumerate(chunk(read_file(path))):
            ids.append(f"{path.name}-{i}")
            docs.append(piece)
            metas.append({"source": path.name, "chunk": i})
    if ids:
        col.upsert(ids=ids, documents=docs, metadatas=metas)  # re-running is safe
    return len(ids)


if __name__ == "__main__":
    print(f"Indexed {ingest()} chunks")

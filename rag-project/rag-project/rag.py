"""Retrieve relevant chunks and ask Claude to answer from them."""
import anthropic

import config
from ingest import get_collection

client = anthropic.Anthropic()

SYSTEM = (
    "You answer questions using only the provided context. "
    "Cite sources like [filename]. If the context does not contain the answer, "
    "say you don't know instead of guessing."
)


def retrieve(question: str, k: int = config.TOP_K):
    res = get_collection().query(query_texts=[question], n_results=k)
    return list(zip(res["documents"][0], res["metadatas"][0]))


def answer(question: str):
    hits = retrieve(question)
    context = "\n\n".join(f"[{m['source']}]\n{d}" for d, m in hits)
    msg = client.messages.create(
        model=config.MODEL,
        max_tokens=1000,
        system=SYSTEM,
        messages=[{
            "role": "user",
            "content": f"Context:\n{context}\n\nQuestion: {question}",
        }],
    )
    sources = sorted({m["source"] for _, m in hits})
    return msg.content[0].text, sources

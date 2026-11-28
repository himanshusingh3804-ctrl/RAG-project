# RAG Project

Minimal Retrieval-Augmented Generation pipeline:
documents -> chunks -> embeddings (ChromaDB) -> top-k retrieval -> Claude answer with sources.

## Setup
    pip install -r requirements.txt
    cp .env.example .env      # add your ANTHROPIC_API_KEY

## Use
1. Put .txt / .md / .pdf files in `data/`
2. `python main.py ingest`
3. `python main.py ask "How many days of paid leave do I get?"`
   or `python main.py chat`

## Tuning (config.py)
- CHUNK_WORDS / CHUNK_OVERLAP: smaller chunks = more precise retrieval
- TOP_K: more context vs. more noise
- Swap the embedding model by passing an embedding_function to get_or_create_collection

## Next steps
Reranking, hybrid (BM25 + vector) search, a Streamlit/FastAPI front end, retrieval evals.

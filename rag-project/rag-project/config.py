import os
from dotenv import load_dotenv

load_dotenv()

DATA_DIR = "data"
DB_DIR = ".chroma"
COLLECTION = "docs"
CHUNK_WORDS = 200      # words per chunk
CHUNK_OVERLAP = 40     # words shared between neighbouring chunks
TOP_K = 4              # chunks retrieved per question
MODEL = os.getenv("CLAUDE_MODEL", "claude-sonnet-5-5")

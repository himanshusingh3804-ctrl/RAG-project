import sys

from ingest import ingest
from rag import answer

USAGE = "Usage:\n  python main.py ingest\n  python main.py ask \"your question\"\n  python main.py chat"


def ask(q: str):
    text, sources = answer(q)
    print(f"\n{text}\n\nSources: {', '.join(sources)}\n")


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(USAGE)
    elif args[0] == "ingest":
        print(f"Indexed {ingest()} chunks")
    elif args[0] == "ask" and len(args) > 1:
        ask(" ".join(args[1:]))
    elif args[0] == "chat":
        while (q := input("You: ").strip()) not in {"", "exit", "quit"}:
            ask(q)
    else:
        print(USAGE)

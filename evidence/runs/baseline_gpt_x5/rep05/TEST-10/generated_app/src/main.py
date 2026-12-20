import os
import sys
import sqlite3
import math
import re

DB_PATH = "embeddings.db"

# Simple tokenizer: split on non-alphanumeric
TOKEN_RE = re.compile(r"\w+")

# Embedding dimension
EMBED_DIM = 100

# Seed for reproducible embeddings
SEED = 42


def tokenize(text: str) -> list[str]:
    return TOKEN_RE.findall(text.lower())


def word_hash(word: str) -> int:
    # Simple deterministic hash for a word
    h = 0
    for c in word:
        h = (h * 31 + ord(c)) & 0xFFFFFFFF
    return h


def word_embedding(word: str) -> list[float]:
    # Generate a deterministic embedding vector for a word
    h = word_hash(word) ^ SEED
    vec = []
    for i in range(EMBED_DIM):
        # Simple pseudo-random float in [-1,1]
        h = (h * 1664525 + 1013904223) & 0xFFFFFFFF
        val = ((h / 0xFFFFFFFF) * 2) - 1
        vec.append(val)
    return vec


def embed_text(text: str) -> list[float]:
    tokens = tokenize(text)
    if not tokens:
        return [0.0] * EMBED_DIM
    vec = [0.0] * EMBED_DIM
    for token in tokens:
        wvec = word_embedding(token)
        for i in range(EMBED_DIM):
            vec[i] += wvec[i]
    # Normalize by token count
    n = len(tokens)
    vec = [v / n for v in vec]
    return vec


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = 0.0
    norm_a = 0.0
    norm_b = 0.0
    for x, y in zip(a, b):
        dot += x * y
        norm_a += x * x
        norm_b += y * y
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (math.sqrt(norm_a) * math.sqrt(norm_b))


class EmbeddingDB:
    def __init__(self, path=DB_PATH):
        self.conn = sqlite3.connect(path)
        self._init_db()

    def _init_db(self):
        c = self.conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT UNIQUE,
                content TEXT
            )
        """)
        c.execute("""
            CREATE TABLE IF NOT EXISTS embeddings (
                doc_id INTEGER PRIMARY KEY,
                vector BLOB,
                FOREIGN KEY(doc_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        """)
        self.conn.commit()

    def add_document(self, filename: str, content: str, embedding: list[float]):
        c = self.conn.cursor()
        c.execute("INSERT OR REPLACE INTO documents (filename, content) VALUES (?, ?)"
                  , (filename, content))
        doc_id = c.lastrowid
        # Store embedding as bytes (float32)
        import struct
        vec_bytes = struct.pack(f'<{EMBED_DIM}f', *embedding)
        c.execute("INSERT OR REPLACE INTO embeddings (doc_id, vector) VALUES (?, ?)"
                  , (doc_id, vec_bytes))
        self.conn.commit()

    def get_all_embeddings(self) -> list[tuple[int, str, str, list[float]]]:
        # Returns list of (doc_id, filename, content, embedding)
        c = self.conn.cursor()
        c.execute("""
            SELECT d.id, d.filename, d.content, e.vector
            FROM documents d JOIN embeddings e ON d.id = e.doc_id
        """)
        rows = c.fetchall()
        import struct
        results = []
        for doc_id, filename, content, vec_bytes in rows:
            vec = list(struct.unpack(f'<{EMBED_DIM}f', vec_bytes))
            results.append((doc_id, filename, content, vec))
        return results


def index_folder(folder_path: str, db: EmbeddingDB):
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                with open(full_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                embedding = embed_text(content)
                db.add_document(full_path, content, embedding)
                print(f"Indexed: {full_path}")


def answer_question(question: str, db: EmbeddingDB, top_k=3) -> str:
    q_emb = embed_text(question)
    docs = db.get_all_embeddings()
    scored = []
    for doc_id, filename, content, emb in docs:
        score = cosine_similarity(q_emb, emb)
        scored.append((score, filename, content))
    scored.sort(reverse=True, key=lambda x: x[0])
    if not scored or scored[0][0] == 0:
        return "No relevant documents found."
    # Return top_k documents content snippets
    response = []
    for score, filename, content in scored[:top_k]:
        snippet = content[:500].replace('\n', ' ').strip()
        response.append(f"File: {filename}\nScore: {score:.4f}\nSnippet: {snippet}\n")
    return "\n---\n".join(response)


def main():
    if len(sys.argv) < 3:
        print("Usage:")
        print("  python main.py index <folder_path>")
        print("  python main.py ask <question>")
        sys.exit(1)

    command = sys.argv[1].lower()
    db = EmbeddingDB()

    if command == "index":
        folder = sys.argv[2]
        if not os.path.isdir(folder):
            print(f"Error: {folder} is not a directory.")
            sys.exit(1)
        index_folder(folder, db)
        print("Indexing complete.")

    elif command == "ask":
        question = ' '.join(sys.argv[2:])
        if not question:
            print("Please provide a question to ask.")
            sys.exit(1)
        answer = answer_question(question, db)
        print(answer)

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()

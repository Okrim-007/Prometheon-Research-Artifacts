import os
import sys
import sqlite3
import math
import re

DB_PATH = "embeddings.db"

# Simple tokenizer: split on non-alphanumeric
TOKEN_RE = re.compile(r"\w+")

# Predefined small word embeddings for demonstration (random but fixed vectors)
# In real use, replace with a proper embedding model
WORD_EMBEDDINGS = {}

import random
random.seed(42)

# Generate deterministic embeddings for words
for c in range(ord('a'), ord('z')+1):
    WORD_EMBEDDINGS[chr(c)] = [0.0]*10

def get_word_embedding(word: str) -> list[float]:
    # Sum char embeddings
    vec = [0.0]*10
    for ch in word.lower():
        if ch in WORD_EMBEDDINGS:
            for i in range(10):
                vec[i] += WORD_EMBEDDINGS[ch][i]
        else:
            # For unknown chars, add small random vector
            random.seed(ord(ch))
            for i in range(10):
                vec[i] += random.uniform(-0.1, 0.1)
    # Normalize
    norm = math.sqrt(sum(x*x for x in vec))
    if norm > 0:
        vec = [x/norm for x in vec]
    return vec


def embed_text(text: str) -> list[float]:
    words = TOKEN_RE.findall(text.lower())
    if not words:
        return [0.0]*10
    vec = [0.0]*10
    for w in words:
        wv = get_word_embedding(w)
        for i in range(10):
            vec[i] += wv[i]
    # Average
    vec = [x/len(words) for x in vec]
    # Normalize
    norm = math.sqrt(sum(x*x for x in vec))
    if norm > 0:
        vec = [x/norm for x in vec]
    return vec


def cosine_similarity(v1: list[float], v2: list[float]) -> float:
    return sum(a*b for a,b in zip(v1,v2))


def init_db(conn: sqlite3.Connection):
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT UNIQUE,
        content TEXT
    )""")
    c.execute("""
    CREATE TABLE IF NOT EXISTS embeddings (
        doc_id INTEGER PRIMARY KEY,
        embedding BLOB,
        FOREIGN KEY(doc_id) REFERENCES documents(id) ON DELETE CASCADE
    )""")
    conn.commit()


def vector_to_blob(vec: list[float]) -> bytes:
    import struct
    return struct.pack(f'{len(vec)}f', *vec)

def blob_to_vector(blob: bytes) -> list[float]:
    import struct
    n = len(blob)//4
    return list(struct.unpack(f'{n}f', blob))


def index_folder(folder: str, conn: sqlite3.Connection):
    c = conn.cursor()
    for root, _, files in os.walk(folder):
        for fname in files:
            if not fname.lower().endswith('.txt'):
                continue
            path = os.path.join(root, fname)
            with open(path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            embedding = embed_text(content)
            try:
                c.execute("INSERT OR REPLACE INTO documents (path, content) VALUES (?, ?)", (path, content))
                doc_id = c.lastrowid
                if doc_id == 0:
                    # If replaced existing, get id
                    c.execute("SELECT id FROM documents WHERE path = ?", (path,))
                    doc_id = c.fetchone()[0]
                c.execute("INSERT OR REPLACE INTO embeddings (doc_id, embedding) VALUES (?, ?)"
                          , (doc_id, vector_to_blob(embedding)))
                print(f"Indexed: {path}")
            except Exception as e:
                print(f"Failed to index {path}: {e}")
    conn.commit()


def query_index(query: str, conn: sqlite3.Connection, top_k: int = 3) -> list[tuple[str, float]]:
    q_emb = embed_text(query)
    c = conn.cursor()
    c.execute("SELECT documents.path, documents.content, embeddings.embedding FROM documents JOIN embeddings ON documents.id = embeddings.doc_id")
    results = []
    for path, content, emb_blob in c.fetchall():
        emb = blob_to_vector(emb_blob)
        sim = cosine_similarity(q_emb, emb)
        results.append((path, content, sim))
    results.sort(key=lambda x: x[2], reverse=True)
    return [(r[0], r[2]) for r in results[:top_k]]


def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <index|query> <folder|query_text>")
        sys.exit(1)

    mode = sys.argv[1].lower()
    arg = sys.argv[2]

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    if mode == 'index':
        folder = arg
        if not os.path.isdir(folder):
            print(f"Error: {folder} is not a directory")
            sys.exit(1)
        index_folder(folder, conn)
    elif mode == 'query':
        query = arg
        results = query_index(query, conn)
        if not results:
            print("No documents found.")
        else:
            print(f"Top {len(results)} results for query: '{query}'")
            for path, score in results:
                print(f"{score:.4f} - {path}")
    else:
        print("Unknown mode. Use 'index' or 'query'.")
        sys.exit(1)

if __name__ == '__main__':
    main()

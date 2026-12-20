import os
import sys
import sqlite3
import math
import re

DB_PATH = "embeddings.db"

# Simple tokenizer and embedding: lowercase words, count frequencies
# Embedding vector: dict[word] = count

def tokenize(text):
    # Lowercase, split on non-word chars
    tokens = re.findall(r"\b\w+\b", text.lower())
    return tokens

def embed(text):
    tokens = tokenize(text)
    vec = {}
    for t in tokens:
        vec[t] = vec.get(t, 0) + 1
    return vec

def cosine_similarity(vec1, vec2):
    # Compute cosine similarity between two sparse vectors (dicts)
    dot = 0
    norm1 = 0
    norm2 = 0
    for k, v in vec1.items():
        norm1 += v * v
n    for v in vec2.values():
        norm2 += v * v
    for k, v in vec1.items():
        if k in vec2:
            dot += v * vec2[k]
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot / (math.sqrt(norm1) * math.sqrt(norm2))

def serialize_embedding(vec):
    # Store as word:count pairs joined by commas
    return ",".join(f"{k}:{v}" for k, v in vec.items())

def deserialize_embedding(s):
    vec = {}
    if not s:
        return vec
    for pair in s.split(","):
        if ":" in pair:
            k, v = pair.split(":", 1)
            vec[k] = int(v)
    return vec

def init_db(conn):
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        path TEXT UNIQUE,
        content TEXT,
        embedding TEXT
    )""")
    conn.commit()

def index_folder(conn, folder):
    c = conn.cursor()
    for root, _, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(".txt"):
                path = os.path.join(root, file)
                with open(path, "r", encoding="utf-8", errors="ignore") as f:
                    content = f.read()
                emb = embed(content)
                emb_s = serialize_embedding(emb)
                c.execute("""
                INSERT OR REPLACE INTO documents (path, content, embedding) VALUES (?, ?, ?)
                """, (path, content, emb_s))
    conn.commit()

def query(conn, question, top_k=3):
    q_emb = embed(question)
    c = conn.cursor()
    c.execute("SELECT path, content, embedding FROM documents")
    results = []
    for path, content, emb_s in c.fetchall():
        emb = deserialize_embedding(emb_s)
        sim = cosine_similarity(q_emb, emb)
        results.append((sim, path, content))
    results.sort(reverse=True, key=lambda x: x[0])
    return results[:top_k]

def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <index|query> <folder|question>")
        sys.exit(1)

    mode = sys.argv[1].lower()
    arg = sys.argv[2]

    conn = sqlite3.connect(DB_PATH)
    init_db(conn)

    if mode == "index":
        folder = arg
        if not os.path.isdir(folder):
            print(f"Error: {folder} is not a directory.")
            sys.exit(1)
        print(f"Indexing folder: {folder}")
        index_folder(conn, folder)
        print("Indexing complete.")
    elif mode == "query":
        question = arg
        print(f"Query: {question}")
        results = query(conn, question)
        if not results:
            print("No documents found.")
            sys.exit(0)
        print(f"Top {len(results)} results:")
        for i, (sim, path, content) in enumerate(results, 1):
            print(f"\nResult {i}: (score: {sim:.4f})")
            print(f"Path: {path}")
            snippet = content[:500].replace('\n', ' ') + ('...' if len(content) > 500 else '')
            print(f"Content snippet: {snippet}")
    else:
        print("Unknown mode. Use 'index' or 'query'.")
        sys.exit(1)

if __name__ == "__main__":
    main()

import os
import sys
import sqlite3
import math
import re

DB_PATH = "embeddings.db"

# Simple tokenizer: split on non-alphanumeric
TOKEN_RE = re.compile(r"\w+")

# Parameters for embedding
EMBEDDING_DIM = 100

# Build a simple deterministic embedding for a text
# by hashing tokens and creating a vector of counts mod some prime
# This is a toy embedding for demonstration only.

def tokenize(text):
    return TOKEN_RE.findall(text.lower())

def token_hash(token):
    # Simple hash function for token to int
    h = 0
    for c in token:
        h = (h * 31 + ord(c)) % 1000003
    return h

def embed_text(text):
    vec = [0] * EMBEDDING_DIM
    tokens = tokenize(text)
    for t in tokens:
        h = token_hash(t) % EMBEDDING_DIM
        vec[h] += 1
    # Normalize vector
    norm = math.sqrt(sum(x*x for x in vec))
    if norm > 0:
        vec = [x / norm for x in vec]
    return vec

def cosine_similarity(v1, v2):
    return sum(x*y for x,y in zip(v1,v2))

class EmbeddingDB:
    def __init__(self, db_path=DB_PATH):
        self.conn = sqlite3.connect(db_path)
        self._create_tables()

    def _create_tables(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT UNIQUE,
                content TEXT
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS embeddings (
                doc_id INTEGER PRIMARY KEY,
                embedding BLOB,
                FOREIGN KEY(doc_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        ''')
        self.conn.commit()

    def add_document(self, path, content):
        c = self.conn.cursor()
        c.execute('INSERT OR IGNORE INTO documents (path, content) VALUES (?, ?)', (path, content))
        self.conn.commit()
        c.execute('SELECT id FROM documents WHERE path = ?', (path,))
        doc_id = c.fetchone()[0]
        embedding = embed_text(content)
        emb_blob = bytes(float_to_bytes(f) for f in embedding)
        c.execute('INSERT OR REPLACE INTO embeddings (doc_id, embedding) VALUES (?, ?)', (doc_id, emb_blob))
        self.conn.commit()

    def get_all_embeddings(self):
        c = self.conn.cursor()
        c.execute('''
            SELECT d.id, d.path, d.content, e.embedding
            FROM documents d JOIN embeddings e ON d.id = e.doc_id
        ''')
        for doc_id, path, content, emb_blob in c.fetchall():
            embedding = bytes_to_float_list(emb_blob)
            yield doc_id, path, content, embedding

    def close(self):
        self.conn.close()

# Helpers to convert float list to bytes and back
import struct

def float_to_bytes(f):
    return struct.pack('f', f)

def bytes_to_float_list(b):
    floats = []
    for i in range(0, len(b), 4):
        floats.append(struct.unpack('f', b[i:i+4])[0])
    return floats


def index_folder(folder_path, db):
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    db.add_document(full_path, content)
                    print(f"Indexed: {full_path}")
                except Exception as e:
                    print(f"Failed to read {full_path}: {e}")


def answer_question(question, db, top_k=3):
    q_emb = embed_text(question)
    candidates = []
    for doc_id, path, content, emb in db.get_all_embeddings():
        sim = cosine_similarity(q_emb, emb)
        candidates.append((sim, path, content))
    candidates.sort(reverse=True, key=lambda x: x[0])
    print(f"Top {top_k} relevant documents:")
    for i, (sim, path, content) in enumerate(candidates[:top_k], 1):
        print(f"{i}. {path} (score: {sim:.4f})")
        snippet = content[:500].replace('\n', ' ') + ('...' if len(content) > 500 else '')
        print(f"   Snippet: {snippet}")


def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <index|query> <folder_path|question>")
        sys.exit(1)

    mode = sys.argv[1].lower()
    db = EmbeddingDB()

    if mode == 'index':
        folder = sys.argv[2]
        if not os.path.isdir(folder):
            print(f"Error: {folder} is not a directory")
            sys.exit(1)
        index_folder(folder, db)
        print("Indexing complete.")

    elif mode == 'query':
        question = ' '.join(sys.argv[2:])
        answer_question(question, db)

    else:
        print("Unknown mode. Use 'index' or 'query'.")

    db.close()

if __name__ == '__main__':
    main()

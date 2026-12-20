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

def vector_to_str(vec):
    # Serialize embedding dict to string for storage
    # Format: word:count separated by spaces
    return " ".join(f"{k}:{v}" for k, v in vec.items())

def str_to_vector(s):
    vec = {}
    if not s:
        return vec
    for pair in s.split():
        if ':' in pair:
            k, v = pair.split(':', 1)
            try:
                vec[k] = int(v)
            except ValueError:
                pass
    return vec

class EmbeddingDB:
    def __init__(self, db_path=DB_PATH):
        self.conn = sqlite3.connect(db_path)
        self._create_table()

    def _create_table(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT UNIQUE,
                content TEXT,
                embedding TEXT
            )
        ''')
        self.conn.commit()

    def add_document(self, filename, content, embedding):
        c = self.conn.cursor()
        try:
            c.execute('INSERT INTO documents (filename, content, embedding) VALUES (?, ?, ?)',
                      (filename, content, vector_to_str(embedding)))
            self.conn.commit()
        except sqlite3.IntegrityError:
            # Update existing
            c.execute('UPDATE documents SET content=?, embedding=? WHERE filename=?',
                      (content, vector_to_str(embedding), filename))
            self.conn.commit()

    def get_all(self):
        c = self.conn.cursor()
        c.execute('SELECT filename, content, embedding FROM documents')
        rows = c.fetchall()
        for filename, content, emb_str in rows:
            yield filename, content, str_to_vector(emb_str)

    def close(self):
        self.conn.close()


def index_folder(folder_path, db):
    # Index all .txt files in folder
    for root, _, files in os.walk(folder_path):
        for file in files:
            if file.lower().endswith('.txt'):
                full_path = os.path.join(root, file)
                try:
                    with open(full_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    embedding = embed(content)
                    db.add_document(full_path, content, embedding)
                    print(f"Indexed: {full_path}")
                except Exception as e:
                    print(f"Failed to index {full_path}: {e}")


def answer_question(question, db, top_k=3):
    q_emb = embed(question)
    candidates = []
    for filename, content, emb in db.get_all():
        sim = cosine_similarity(q_emb, emb)
        candidates.append((sim, filename, content))
    candidates.sort(reverse=True, key=lambda x: x[0])
    if not candidates or candidates[0][0] == 0:
        return "No relevant documents found."
    # Return top_k snippets
    answers = []
    for sim, filename, content in candidates[:top_k]:
        snippet = content.strip().replace('\n', ' ')[:500]
        answers.append(f"File: {filename}\nSimilarity: {sim:.3f}\nContent snippet: {snippet}\n")
    return "\n---\n".join(answers)


def main():
    if len(sys.argv) < 3:
        print("Usage: python main.py <index|ask> <folder_path|question>")
        sys.exit(1)

    mode = sys.argv[1].lower()
    db = EmbeddingDB()

    if mode == "index":
        folder = sys.argv[2]
        if not os.path.isdir(folder):
            print(f"Error: {folder} is not a directory.")
            sys.exit(1)
        index_folder(folder, db)
        print("Indexing complete.")

    elif mode == "ask":
        question = " ".join(sys.argv[2:])
        answer = answer_question(question, db)
        print(answer)

    else:
        print("Unknown mode. Use 'index' or 'ask'.")

    db.close()

if __name__ == "__main__":
    main()

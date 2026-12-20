import os
import sys
import sqlite3
import json
import math
from pathlib import Path
from collections import Counter
import re

class TextIndexer:
    def __init__(self, db_path="index.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.setup_database()
    
    def setup_database(self):
        cursor = self.conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filepath TEXT UNIQUE,
                content TEXT,
                word_count INTEGER
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS term_frequencies (
                doc_id INTEGER,
                term TEXT,
                frequency INTEGER,
                FOREIGN KEY (doc_id) REFERENCES documents(id),
                PRIMARY KEY (doc_id, term)
            )
        """)
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS idf_scores (
                term TEXT PRIMARY KEY,
                idf REAL
            )
        """)
        self.conn.commit()
    
    def tokenize(self, text):
        text = text.lower()
        tokens = re.findall(r'\b[a-z0-9]+\b', text)
        return tokens
    
    def index_folder(self, folder_path):
        folder = Path(folder_path)
        if not folder.exists():
            print(f"Folder {folder_path} does not exist")
            return
        
        text_files = list(folder.glob('**/*.txt'))
        print(f"Found {len(text_files)} text files")
        
        for filepath in text_files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                self.index_document(str(filepath), content)
                print(f"Indexed: {filepath}")
            except Exception as e:
                print(f"Error indexing {filepath}: {e}")
        
        self.calculate_idf()
        print("Indexing complete")
    
    def index_document(self, filepath, content):
        cursor = self.conn.cursor()
        
        tokens = self.tokenize(content)
        word_count = len(tokens)
        term_freq = Counter(tokens)
        
        cursor.execute("""
            INSERT OR REPLACE INTO documents (filepath, content, word_count)
            VALUES (?, ?, ?)
        """, (filepath, content, word_count))
        
        doc_id = cursor.lastrowid
        if doc_id == 0:
            cursor.execute("SELECT id FROM documents WHERE filepath = ?", (filepath,))
            doc_id = cursor.fetchone()[0]
        
        cursor.execute("DELETE FROM term_frequencies WHERE doc_id = ?", (doc_id,))
        
        for term, freq in term_freq.items():
            cursor.execute("""
                INSERT INTO term_frequencies (doc_id, term, frequency)
                VALUES (?, ?, ?)
            """, (doc_id, term, freq))
        
        self.conn.commit()
    
    def calculate_idf(self):
        cursor = self.conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM documents")
        total_docs = cursor.fetchone()[0]
        
        if total_docs == 0:
            return
        
        cursor.execute("""
            SELECT term, COUNT(DISTINCT doc_id) as doc_count
            FROM term_frequencies
            GROUP BY term
        """)
        
        cursor.execute("DELETE FROM idf_scores")
        
        for term, doc_count in cursor.fetchall():
            idf = math.log(total_docs / doc_count)
            cursor.execute("""
                INSERT INTO idf_scores (term, idf)
                VALUES (?, ?)
            """, (term, idf))
        
        self.conn.commit()
    
    def get_tfidf_vector(self, doc_id):
        cursor = self.conn.cursor()
        
        cursor.execute("""
            SELECT tf.term, tf.frequency, idf.idf, d.word_count
            FROM term_frequencies tf
            JOIN idf_scores idf ON tf.term = idf.term
            JOIN documents d ON tf.doc_id = d.id
            WHERE tf.doc_id = ?
        """, (doc_id,))
        
        vector = {}
        for term, freq, idf, word_count in cursor.fetchall():
            tf = freq / word_count if word_count > 0 else 0
            vector[term] = tf * idf
        
        return vector
    
    def get_query_vector(self, query):
        tokens = self.tokenize(query)
        term_freq = Counter(tokens)
        total_terms = len(tokens)
        
        cursor = self.conn.cursor()
        vector = {}
        
        for term, freq in term_freq.items():
            cursor.execute("SELECT idf FROM idf_scores WHERE term = ?", (term,))
            result = cursor.fetchone()
            if result:
                tf = freq / total_terms
                vector[term] = tf * result[0]
        
        return vector
    
    def cosine_similarity(self, vec1, vec2):
        all_terms = set(vec1.keys()) | set(vec2.keys())
        
        dot_product = sum(vec1.get(term, 0) * vec2.get(term, 0) for term in all_terms)
        
        mag1 = math.sqrt(sum(v**2 for v in vec1.values()))
        mag2 = math.sqrt(sum(v**2 for v in vec2.values()))
        
        if mag1 == 0 or mag2 == 0:
            return 0
        
        return dot_product / (mag1 * mag2)
    
    def search(self, query, top_k=5):
        cursor = self.conn.cursor()
        cursor.execute("SELECT id, filepath FROM documents")
        documents = cursor.fetchall()
        
        if not documents:
            return []
        
        query_vector = self.get_query_vector(query)
        
        if not query_vector:
            return []
        
        results = []
        for doc_id, filepath in documents:
            doc_vector = self.get_tfidf_vector(doc_id)
            similarity = self.cosine_similarity(query_vector, doc_vector)
            results.append((filepath, similarity, doc_id))
        
        results.sort(key=lambda x: x[1], reverse=True)
        return results[:top_k]
    
    def answer_question(self, question, context_chars=500):
        results = self.search(question, top_k=3)
        
        if not results:
            return "No relevant documents found."
        
        cursor = self.conn.cursor()
        answer_parts = []
        
        for filepath, similarity, doc_id in results:
            if similarity < 0.01:
                continue
            
            cursor.execute("SELECT content FROM documents WHERE id = ?", (doc_id,))
            content = cursor.fetchone()[0]
            
            query_terms = self.tokenize(question)
            best_pos = 0
            best_score = 0
            
            content_lower = content.lower()
            for term in query_terms:
                pos = content_lower.find(term)
                if pos != -1:
                    score = sum(1 for t in query_terms if t in content_lower[max(0, pos-200):pos+200])
                    if score > best_score:
                        best_score = score
                        best_pos = pos
            
            start = max(0, best_pos - context_chars // 2)
            end = min(len(content), best_pos + context_chars // 2)
            excerpt = content[start:end].strip()
            
            if start > 0:
                excerpt = "..." + excerpt
            if end < len(content):
                excerpt = excerpt + "..."
            
            answer_parts.append(f"From {Path(filepath).name} (relevance: {similarity:.2f}):\n{excerpt}")
        
        if not answer_parts:
            return "No relevant information found in the indexed documents."
        
        return "\n\n".join(answer_parts)
    
    def close(self):
        self.conn.close()

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  Index a folder: python main.py index <folder_path>")
        print("  Ask a question: python main.py ask <question>")
        print("  Search: python main.py search <query>")
        return
    
    command = sys.argv[1]
    indexer = TextIndexer()
    
    try:
        if command == "index":
            if len(sys.argv) < 3:
                print("Please provide a folder path to index")
                return
            folder_path = sys.argv[2]
            indexer.index_folder(folder_path)
        
        elif command == "ask":
            if len(sys.argv) < 3:
                print("Please provide a question")
                return
            question = " ".join(sys.argv[2:])
            answer = indexer.answer_question(question)
            print("\nAnswer:")
            print(answer)
        
        elif command == "search":
            if len(sys.argv) < 3:
                print("Please provide a search query")
                return
            query = " ".join(sys.argv[2:])
            results = indexer.search(query)
            print("\nSearch Results:")
            for filepath, similarity, _ in results:
                print(f"  {Path(filepath).name}: {similarity:.4f}")
        
        else:
            print(f"Unknown command: {command}")
            print("Available commands: index, ask, search")
    
    finally:
        indexer.close()

if __name__ == "__main__":
    main()

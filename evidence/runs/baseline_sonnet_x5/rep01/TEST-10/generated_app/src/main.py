import os
import sys
import sqlite3
import json
import math
from pathlib import Path
from collections import Counter
import re

class LocalEmbedder:
    def __init__(self):
        self.idf_cache = {}
        self.vocab = set()
    
    def tokenize(self, text):
        text = text.lower()
        tokens = re.findall(r'\b\w+\b', text)
        return tokens
    
    def compute_tf(self, tokens):
        counter = Counter(tokens)
        total = len(tokens)
        if total == 0:
            return {}
        return {word: count / total for word, count in counter.items()}
    
    def compute_idf(self, documents):
        doc_count = len(documents)
        word_doc_count = Counter()
        
        for doc in documents:
            unique_words = set(self.tokenize(doc))
            for word in unique_words:
                word_doc_count[word] += 1
        
        idf = {}
        for word, count in word_doc_count.items():
            idf[word] = math.log(doc_count / count)
        
        return idf
    
    def embed(self, text, idf=None):
        tokens = self.tokenize(text)
        tf = self.compute_tf(tokens)
        
        if idf is None:
            idf = self.idf_cache
        
        embedding = {}
        for word, tf_val in tf.items():
            idf_val = idf.get(word, 0)
            embedding[word] = tf_val * idf_val
        
        return embedding
    
    def cosine_similarity(self, emb1, emb2):
        all_words = set(emb1.keys()) | set(emb2.keys())
        
        dot_product = sum(emb1.get(w, 0) * emb2.get(w, 0) for w in all_words)
        
        mag1 = math.sqrt(sum(v * v for v in emb1.values()))
        mag2 = math.sqrt(sum(v * v for v in emb2.values()))
        
        if mag1 == 0 or mag2 == 0:
            return 0.0
        
        return dot_product / (mag1 * mag2)

class DocumentIndexer:
    def __init__(self, db_path='document_index.db'):
        self.db_path = db_path
        self.embedder = LocalEmbedder()
        self.init_db()
    
    def init_db(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filepath TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                embedding TEXT NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS idf_data (
                word TEXT PRIMARY KEY,
                idf_value REAL NOT NULL
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def index_folder(self, folder_path):
        folder = Path(folder_path)
        if not folder.exists() or not folder.is_dir():
            print(f"Error: {folder_path} is not a valid directory")
            return
        
        documents = []
        filepaths = []
        
        for file_path in folder.rglob('*.txt'):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                    documents.append(content)
                    filepaths.append(str(file_path))
            except Exception as e:
                print(f"Error reading {file_path}: {e}")
        
        if not documents:
            print("No .txt files found in the folder")
            return
        
        print(f"Indexing {len(documents)} documents...")
        
        idf = self.embedder.compute_idf(documents)
        self.embedder.idf_cache = idf
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM documents')
        cursor.execute('DELETE FROM idf_data')
        
        for word, idf_val in idf.items():
            cursor.execute('INSERT INTO idf_data (word, idf_value) VALUES (?, ?)', (word, idf_val))
        
        for filepath, content in zip(filepaths, documents):
            embedding = self.embedder.embed(content, idf)
            embedding_json = json.dumps(embedding)
            
            cursor.execute('''
                INSERT OR REPLACE INTO documents (filepath, content, embedding)
                VALUES (?, ?, ?)
            ''', (filepath, content, embedding_json))
        
        conn.commit()
        conn.close()
        
        print(f"Indexed {len(documents)} documents successfully")
    
    def load_idf(self):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT word, idf_value FROM idf_data')
        rows = cursor.fetchall()
        
        idf = {word: idf_val for word, idf_val in rows}
        self.embedder.idf_cache = idf
        
        conn.close()
        return idf
    
    def search(self, query, top_k=3):
        idf = self.load_idf()
        
        if not idf:
            print("No documents indexed yet. Please index a folder first.")
            return []
        
        query_embedding = self.embedder.embed(query, idf)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT id, filepath, content, embedding FROM documents')
        rows = cursor.fetchall()
        
        results = []
        for doc_id, filepath, content, embedding_json in rows:
            doc_embedding = json.loads(embedding_json)
            similarity = self.embedder.cosine_similarity(query_embedding, doc_embedding)
            results.append((similarity, filepath, content))
        
        conn.close()
        
        results.sort(reverse=True, key=lambda x: x[0])
        return results[:top_k]
    
    def answer_question(self, question):
        results = self.search(question, top_k=3)
        
        if not results:
            return "No relevant documents found."
        
        answer_parts = []
        answer_parts.append(f"Question: {question}\n")
        answer_parts.append("Based on the indexed documents:\n")
        
        for i, (score, filepath, content) in enumerate(results, 1):
            answer_parts.append(f"\n[Document {i}] {filepath} (relevance: {score:.3f})")
            
            sentences = content.split('.')
            relevant_sentences = []
            query_words = set(self.embedder.tokenize(question))
            
            for sentence in sentences[:10]:
                sentence_words = set(self.embedder.tokenize(sentence))
                if query_words & sentence_words:
                    relevant_sentences.append(sentence.strip())
            
            if relevant_sentences:
                answer_parts.append("Relevant excerpts:")
                for sentence in relevant_sentences[:3]:
                    if sentence:
                        answer_parts.append(f"  - {sentence}.")
            else:
                preview = content[:300].replace('\n', ' ')
                answer_parts.append(f"Preview: {preview}...")
        
        return '\n'.join(answer_parts)

def main():
    indexer = DocumentIndexer()
    
    print("Document Indexer and Question Answering System")
    print("="*50)
    
    while True:
        print("\nOptions:")
        print("1. Index a folder")
        print("2. Ask a question")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            folder_path = input("Enter the folder path to index: ").strip()
            indexer.index_folder(folder_path)
        
        elif choice == '2':
            question = input("Enter your question: ").strip()
            if question:
                answer = indexer.answer_question(question)
                print("\n" + answer)
        
        elif choice == '3':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()

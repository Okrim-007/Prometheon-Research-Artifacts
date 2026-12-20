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
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filepath TEXT UNIQUE,
                content TEXT,
                word_count INTEGER
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS term_frequencies (
                doc_id INTEGER,
                term TEXT,
                frequency INTEGER,
                FOREIGN KEY (doc_id) REFERENCES documents(id),
                PRIMARY KEY (doc_id, term)
            )
        ''')
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_term ON term_frequencies(term)
        ''')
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
                with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                self.index_document(str(filepath), content)
                print(f"Indexed: {filepath}")
            except Exception as e:
                print(f"Error indexing {filepath}: {e}")
        
        self.conn.commit()
        print("Indexing complete")
    
    def index_document(self, filepath, content):
        cursor = self.conn.cursor()
        
        cursor.execute('SELECT id FROM documents WHERE filepath = ?', (filepath,))
        existing = cursor.fetchone()
        if existing:
            doc_id = existing[0]
            cursor.execute('DELETE FROM term_frequencies WHERE doc_id = ?', (doc_id,))
        else:
            cursor.execute('INSERT INTO documents (filepath, content, word_count) VALUES (?, ?, ?)',
                         (filepath, content, 0))
            doc_id = cursor.lastrowid
        
        tokens = self.tokenize(content)
        word_count = len(tokens)
        term_freq = Counter(tokens)
        
        cursor.execute('UPDATE documents SET content = ?, word_count = ? WHERE id = ?',
                     (content, word_count, doc_id))
        
        for term, freq in term_freq.items():
            cursor.execute('INSERT INTO term_frequencies (doc_id, term, frequency) VALUES (?, ?, ?)',
                         (doc_id, term, freq))
    
    def get_document_count(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM documents')
        return cursor.fetchone()[0]
    
    def get_documents_with_term(self, term):
        cursor = self.conn.cursor()
        cursor.execute('''
            SELECT doc_id, frequency FROM term_frequencies WHERE term = ?
        ''', (term.lower(),))
        return cursor.fetchall()
    
    def calculate_tfidf(self, term, doc_id, term_freq):
        cursor = self.conn.cursor()
        cursor.execute('SELECT word_count FROM documents WHERE id = ?', (doc_id,))
        word_count = cursor.fetchone()[0]
        
        if word_count == 0:
            tf = 0
        else:
            tf = term_freq / word_count
        
        total_docs = self.get_document_count()
        docs_with_term = len(self.get_documents_with_term(term))
        
        if docs_with_term == 0:
            idf = 0
        else:
            idf = math.log(total_docs / docs_with_term)
        
        return tf * idf
    
    def search(self, query, top_k=5):
        query_terms = self.tokenize(query)
        if not query_terms:
            return []
        
        doc_scores = {}
        
        for term in query_terms:
            docs_with_term = self.get_documents_with_term(term)
            for doc_id, freq in docs_with_term:
                tfidf = self.calculate_tfidf(term, doc_id, freq)
                if doc_id not in doc_scores:
                    doc_scores[doc_id] = 0
                doc_scores[doc_id] += tfidf
        
        sorted_docs = sorted(doc_scores.items(), key=lambda x: x[1], reverse=True)
        
        results = []
        cursor = self.conn.cursor()
        for doc_id, score in sorted_docs[:top_k]:
            cursor.execute('SELECT filepath, content FROM documents WHERE id = ?', (doc_id,))
            filepath, content = cursor.fetchone()
            results.append({
                'filepath': filepath,
                'score': score,
                'content': content
            })
        
        return results
    
    def answer_question(self, question):
        results = self.search(question, top_k=3)
        
        if not results:
            return "No relevant documents found."
        
        answer_parts = []
        answer_parts.append(f"Question: {question}\n")
        answer_parts.append("Based on the indexed documents:\n")
        
        for i, result in enumerate(results, 1):
            filepath = result['filepath']
            content = result['content']
            score = result['score']
            
            snippet = content[:500] + '...' if len(content) > 500 else content
            answer_parts.append(f"\n[{i}] {filepath} (relevance: {score:.4f})")
            answer_parts.append(f"    {snippet}\n")
        
        return '\n'.join(answer_parts)
    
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
            question = ' '.join(sys.argv[2:])
            answer = indexer.answer_question(question)
            print(answer)
        
        elif command == "search":
            if len(sys.argv) < 3:
                print("Please provide a search query")
                return
            query = ' '.join(sys.argv[2:])
            results = indexer.search(query)
            if not results:
                print("No results found")
            else:
                for i, result in enumerate(results, 1):
                    print(f"\n[{i}] {result['filepath']} (score: {result['score']:.4f})")
                    snippet = result['content'][:300] + '...' if len(result['content']) > 300 else result['content']
                    print(f"    {snippet}")
        
        else:
            print(f"Unknown command: {command}")
            print("Available commands: index, ask, search")
    
    finally:
        indexer.close()

if __name__ == "__main__":
    main()

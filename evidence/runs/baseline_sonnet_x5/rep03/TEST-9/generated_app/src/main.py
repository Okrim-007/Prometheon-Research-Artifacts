import os
import sqlite3
import re
from pathlib import Path
from typing import List, Tuple

class DocumentQA:
    def __init__(self, db_path: str = "documents.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.setup_database()
    
    def setup_database(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                content TEXT NOT NULL,
                indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE VIRTUAL TABLE IF NOT EXISTS documents_fts USING fts5(
                filename, content, content='documents', content_rowid='id'
            )
        ''')
        self.conn.commit()
    
    def index_documents(self, folder_path: str):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM documents')
        cursor.execute('DELETE FROM documents_fts')
        
        folder = Path(folder_path)
        if not folder.exists():
            print(f"Folder {folder_path} does not exist")
            return
        
        count = 0
        for file_path in folder.rglob('*.txt'):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    content = f.read()
                cursor.execute(
                    'INSERT INTO documents (filename, content) VALUES (?, ?)',
                    (str(file_path.relative_to(folder)), content)
                )
                doc_id = cursor.lastrowid
                cursor.execute(
                    'INSERT INTO documents_fts (rowid, filename, content) VALUES (?, ?, ?)',
                    (doc_id, str(file_path.relative_to(folder)), content)
                )
                count += 1
            except Exception as e:
                print(f"Error indexing {file_path}: {e}")
        
        self.conn.commit()
        print(f"Indexed {count} documents")
    
    def search_documents(self, query: str, limit: int = 5) -> List[Tuple[str, str, float]]:
        cursor = self.conn.cursor()
        search_terms = ' OR '.join(query.split())
        
        cursor.execute('''
            SELECT d.filename, d.content, rank
            FROM documents_fts fts
            JOIN documents d ON fts.rowid = d.id
            WHERE documents_fts MATCH ?
            ORDER BY rank
            LIMIT ?
        ''', (search_terms, limit))
        
        return cursor.fetchall()
    
    def answer_question(self, question: str) -> str:
        results = self.search_documents(question, limit=3)
        
        if not results:
            return "No relevant documents found to answer this question."
        
        answer_parts = []
        answer_parts.append(f"Based on the indexed documents, here's what I found:\n")
        
        for filename, content, rank in results:
            lines = content.split('\n')
            question_words = set(re.findall(r'\w+', question.lower()))
            
            relevant_lines = []
            for line in lines:
                line_words = set(re.findall(r'\w+', line.lower()))
                if question_words & line_words:
                    relevant_lines.append(line.strip())
            
            if relevant_lines:
                answer_parts.append(f"\nFrom '{filename}':")
                for line in relevant_lines[:3]:
                    if line:
                        answer_parts.append(f"  - {line}")
        
        return '\n'.join(answer_parts)
    
    def close(self):
        self.conn.close()

def main():
    qa = DocumentQA()
    
    print("Document Question Answering System")
    print("="*50)
    
    while True:
        print("\nOptions:")
        print("1. Index documents from a folder")
        print("2. Ask a question")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            folder = input("Enter folder path containing .txt files: ").strip()
            qa.index_documents(folder)
        
        elif choice == '2':
            question = input("Enter your question: ").strip()
            if question:
                answer = qa.answer_question(question)
                print("\n" + answer)
        
        elif choice == '3':
            print("Goodbye!")
            qa.close()
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == '__main__':
    main()

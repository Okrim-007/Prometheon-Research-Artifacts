import os
import sqlite3
import re
from pathlib import Path
from typing import List, Tuple


class DocumentQA:
    def __init__(self, db_path: str = "documents.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.cursor = self.conn.cursor()
        self._init_db()

    def _init_db(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                filename TEXT NOT NULL,
                content TEXT NOT NULL,
                indexed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        self.conn.commit()

    def index_document(self, filepath: str):
        path = Path(filepath)
        if not path.exists():
            print(f"File not found: {filepath}")
            return
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            self.cursor.execute(
                "INSERT INTO documents (filename, content) VALUES (?, ?)",
                (path.name, content)
            )
            self.conn.commit()
            print(f"Indexed: {path.name}")
        except Exception as e:
            print(f"Error indexing {filepath}: {e}")

    def index_directory(self, directory: str):
        dir_path = Path(directory)
        if not dir_path.exists():
            print(f"Directory not found: {directory}")
            return
        
        for file in dir_path.glob("*.txt"):
            self.index_document(str(file))

    def search_documents(self, query: str, limit: int = 5) -> List[Tuple[str, str, float]]:
        query_lower = query.lower()
        query_terms = re.findall(r'\w+', query_lower)
        
        self.cursor.execute("SELECT id, filename, content FROM documents")
        results = []
        
        for doc_id, filename, content in self.cursor.fetchall():
            content_lower = content.lower()
            score = 0
            
            for term in query_terms:
                score += content_lower.count(term)
            
            if score > 0:
                results.append((filename, content, score))
        
        results.sort(key=lambda x: x[2], reverse=True)
        return results[:limit]

    def answer_question(self, question: str) -> str:
        results = self.search_documents(question, limit=3)
        
        if not results:
            return "No relevant documents found to answer this question."
        
        answer_parts = []
        answer_parts.append(f"Based on the indexed documents, here's what I found:\n")
        
        for i, (filename, content, score) in enumerate(results, 1):
            lines = content.split('\n')
            question_lower = question.lower()
            query_terms = re.findall(r'\w+', question_lower)
            
            relevant_lines = []
            for line in lines:
                line_lower = line.lower()
                if any(term in line_lower for term in query_terms):
                    relevant_lines.append(line.strip())
            
            if relevant_lines:
                answer_parts.append(f"\nFrom '{filename}':")
                for line in relevant_lines[:3]:
                    if line:
                        answer_parts.append(f"  - {line}")
        
        return "\n".join(answer_parts)

    def list_documents(self):
        self.cursor.execute("SELECT filename, indexed_at FROM documents")
        docs = self.cursor.fetchall()
        if not docs:
            print("No documents indexed yet.")
            return
        
        print("\nIndexed documents:")
        for filename, indexed_at in docs:
            print(f"  - {filename} (indexed: {indexed_at})")

    def clear_index(self):
        self.cursor.execute("DELETE FROM documents")
        self.conn.commit()
        print("Index cleared.")

    def close(self):
        self.conn.close()


def main():
    qa = DocumentQA()
    
    print("Document Question Answering System")
    print("="*50)
    
    while True:
        print("\nOptions:")
        print("  1. Index a document")
        print("  2. Index a directory")
        print("  3. Ask a question")
        print("  4. List indexed documents")
        print("  5. Clear index")
        print("  6. Exit")
        
        choice = input("\nEnter choice (1-6): ").strip()
        
        if choice == "1":
            filepath = input("Enter document path: ").strip()
            qa.index_document(filepath)
        
        elif choice == "2":
            directory = input("Enter directory path: ").strip()
            qa.index_directory(directory)
        
        elif choice == "3":
            question = input("Enter your question: ").strip()
            if question:
                answer = qa.answer_question(question)
                print("\n" + "="*50)
                print(answer)
                print("="*50)
        
        elif choice == "4":
            qa.list_documents()
        
        elif choice == "5":
            confirm = input("Are you sure? (yes/no): ").strip().lower()
            if confirm == "yes":
                qa.clear_index()
        
        elif choice == "6":
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")
    
    qa.close()


if __name__ == "__main__":
    main()

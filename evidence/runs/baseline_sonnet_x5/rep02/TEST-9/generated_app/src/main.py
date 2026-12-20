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
        
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        self.cursor.execute(
            "INSERT INTO documents (filename, content) VALUES (?, ?)",
            (path.name, content)
        )
        self.conn.commit()
        print(f"Indexed: {path.name}")
    
    def index_directory(self, directory: str):
        path = Path(directory)
        if not path.exists():
            print(f"Directory not found: {directory}")
            return
        
        for file in path.rglob('*.txt'):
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
        
        answer_parts = [f"Based on the indexed documents:\n"]
        
        for filename, content, score in results:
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
                for line in relevant_lines[:5]:
                    if line:
                        answer_parts.append(f"  - {line}")
        
        return '\n'.join(answer_parts)
    
    def list_documents(self):
        self.cursor.execute("SELECT filename, indexed_at FROM documents")
        docs = self.cursor.fetchall()
        if not docs:
            print("No documents indexed.")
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
    
    print("Document Q&A System")
    print("=" * 50)
    print("Commands:")
    print("  index <file_or_directory> - Index documents")
    print("  list - List indexed documents")
    print("  clear - Clear document index")
    print("  ask <question> - Ask a question")
    print("  quit - Exit")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'quit':
                break
            
            if user_input.lower() == 'list':
                qa.list_documents()
            
            elif user_input.lower() == 'clear':
                qa.clear_index()
            
            elif user_input.lower().startswith('index '):
                path = user_input[6:].strip()
                if os.path.isdir(path):
                    qa.index_directory(path)
                else:
                    qa.index_document(path)
            
            elif user_input.lower().startswith('ask '):
                question = user_input[4:].strip()
                answer = qa.answer_question(question)
                print(f"\n{answer}")
            
            else:
                answer = qa.answer_question(user_input)
                print(f"\n{answer}")
        
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"Error: {e}")
    
    qa.close()
    print("Goodbye!")

if __name__ == "__main__":
    main()

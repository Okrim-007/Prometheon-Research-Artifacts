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
        """Index a single text document."""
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
    
    def index_directory(self, directory: str, extensions: List[str] = None):
        """Index all text files in a directory."""
        if extensions is None:
            extensions = ['.txt', '.md', '.log', '.csv', '.json']
        
        dir_path = Path(directory)
        if not dir_path.exists():
            print(f"Directory not found: {directory}")
            return
        
        count = 0
        for file_path in dir_path.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in extensions:
                self.index_document(str(file_path))
                count += 1
        
        print(f"Indexed {count} documents from {directory}")
    
    def search(self, query: str, limit: int = 5) -> List[Tuple[str, str, float]]:
        """Search documents for query terms and return relevant snippets."""
        query_lower = query.lower()
        query_terms = re.findall(r'\w+', query_lower)
        
        if not query_terms:
            return []
        
        self.cursor.execute("SELECT id, filename, content FROM documents")
        results = []
        
        for doc_id, filename, content in self.cursor.fetchall():
            content_lower = content.lower()
            score = 0
            
            for term in query_terms:
                score += content_lower.count(term)
            
            if score > 0:
                snippet = self._extract_snippet(content, query_terms)
                results.append((filename, snippet, score))
        
        results.sort(key=lambda x: x[2], reverse=True)
        return results[:limit]
    
    def _extract_snippet(self, content: str, terms: List[str], context_chars: int = 200) -> str:
        """Extract a relevant snippet containing query terms."""
        content_lower = content.lower()
        
        for term in terms:
            pos = content_lower.find(term)
            if pos != -1:
                start = max(0, pos - context_chars // 2)
                end = min(len(content), pos + context_chars // 2)
                snippet = content[start:end].strip()
                if start > 0:
                    snippet = "..." + snippet
                if end < len(content):
                    snippet = snippet + "..."
                return snippet
        
        return content[:context_chars] + "..."
    
    def answer_question(self, question: str) -> str:
        """Answer a question based on indexed documents."""
        results = self.search(question, limit=3)
        
        if not results:
            return "No relevant information found in the indexed documents."
        
        answer_parts = [f"Based on the indexed documents:\n"]
        
        for i, (filename, snippet, score) in enumerate(results, 1):
            answer_parts.append(f"\n[{i}] From '{filename}' (relevance: {score}):")
            answer_parts.append(f"    {snippet}")
        
        return "\n".join(answer_parts)
    
    def clear_index(self):
        """Clear all indexed documents."""
        self.cursor.execute("DELETE FROM documents")
        self.conn.commit()
        print("Index cleared.")
    
    def close(self):
        """Close database connection."""
        self.conn.close()

def main():
    qa = DocumentQA()
    
    print("Document Q&A System")
    print("=" * 50)
    print("Commands:")
    print("  index <file_or_directory> - Index documents")
    print("  ask <question>            - Ask a question")
    print("  clear                     - Clear index")
    print("  quit                      - Exit")
    print("=" * 50)
    
    while True:
        try:
            user_input = input("\n> ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'quit':
                break
            
            if user_input.lower() == 'clear':
                qa.clear_index()
                continue
            
            if user_input.lower().startswith('index '):
                path = user_input[6:].strip()
                if os.path.isdir(path):
                    qa.index_directory(path)
                elif os.path.isfile(path):
                    qa.index_document(path)
                else:
                    print(f"Path not found: {path}")
                continue
            
            if user_input.lower().startswith('ask '):
                question = user_input[4:].strip()
                answer = qa.answer_question(question)
                print(f"\n{answer}")
                continue
            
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

import sqlite3
import os
import sys
from pathlib import Path

def init_db(db_path: str) -> sqlite3.Connection:
    """Initialize SQLite database for document storage."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    return conn

def load_documents(conn: sqlite3.Connection, doc_dir: str) -> None:
    """Load all text documents from a directory into the database."""
    cursor = conn.cursor()
    doc_path = Path(doc_dir)
    
    if not doc_path.exists():
        doc_path.mkdir(parents=True, exist_ok=True)
        print(f"Created documents directory: {doc_dir}")
        return
    
    for file_path in doc_path.glob('*.txt'):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            cursor.execute(
                'INSERT OR REPLACE INTO documents (filename, content) VALUES (?, ?)',
                (file_path.name, content)
            )
            print(f"Loaded: {file_path.name}")
        except Exception as e:
            print(f"Error loading {file_path.name}: {e}")
    
    conn.commit()

def search_documents(conn: sqlite3.Connection, query: str) -> list[tuple]:
    """Search documents for query terms using simple substring matching."""
    cursor = conn.cursor()
    query_lower = query.lower()
    
    cursor.execute('SELECT filename, content FROM documents')
    results = []
    
    for filename, content in cursor.fetchall():
        if query_lower in content.lower():
            start = max(0, content.lower().find(query_lower) - 50)
            end = min(len(content), content.lower().find(query_lower) + len(query) + 50)
            snippet = content[start:end].strip()
            results.append((filename, snippet))
    
    return results

def answer_question(conn: sqlite3.Connection, question: str) -> str:
    """Answer a question by searching relevant documents."""
    keywords = [word for word in question.lower().split() if len(word) > 3]
    
    if not keywords:
        return "Question too vague. Please ask with more specific terms."
    
    all_results = []
    for keyword in keywords:
        results = search_documents(conn, keyword)
        all_results.extend(results)
    
    if not all_results:
        return "No relevant documents found for your question."
    
    unique_results = {}
    for filename, snippet in all_results:
        if filename not in unique_results:
            unique_results[filename] = snippet
    
    answer = "Based on the documents:\n\n"
    for i, (filename, snippet) in enumerate(unique_results.items(), 1):
        answer += f"{i}. From '{filename}':\n   ...{snippet}...\n\n"
    
    return answer

def interactive_mode(conn: sqlite3.Connection) -> None:
    """Run interactive question-answering loop."""
    print("\n=== Document Question Answerer ===")
    print("Type 'quit' to exit, 'reload' to reload documents\n")
    
    while True:
        try:
            question = input("Ask a question: ").strip()
            
            if question.lower() == 'quit':
                print("Goodbye!")
                break
            elif question.lower() == 'reload':
                load_documents(conn, 'documents')
                print("Documents reloaded.\n")
                continue
            elif not question:
                continue
            
            answer = answer_question(conn, question)
            print(f"\n{answer}")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")

def main() -> None:
    """Main entry point."""
    db_path = 'documents.db'
    doc_dir = 'documents'
    
    conn = init_db(db_path)
    print(f"Database initialized: {db_path}")
    
    load_documents(conn, doc_dir)
    
    interactive_mode(conn)
    
    conn.close()

if __name__ == '__main__':
    main()

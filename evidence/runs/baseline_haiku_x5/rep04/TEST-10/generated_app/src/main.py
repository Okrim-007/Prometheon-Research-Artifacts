import os
import sqlite3
import json
from pathlib import Path
from typing import List, Tuple
import hashlib

def get_simple_embedding(text: str) -> List[float]:
    """Generate a simple deterministic embedding from text using character frequencies."""
    text_lower = text.lower()
    embedding = [0.0] * 128
    
    for i, char in enumerate(text_lower[:1000]):
        if ord(char) < 128:
            embedding[ord(char) % 128] += 1.0
    
    max_val = max(embedding) if max(embedding) > 0 else 1.0
    embedding = [x / max_val for x in embedding]
    
    return embedding

def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    mag1 = sum(a * a for a in vec1) ** 0.5
    mag2 = sum(b * b for b in vec2) ** 0.5
    
    if mag1 == 0 or mag2 == 0:
        return 0.0
    return dot_product / (mag1 * mag2)

def init_database(db_path: str) -> None:
    """Initialize SQLite database for storing documents and embeddings."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            filename TEXT UNIQUE NOT NULL,
            content TEXT NOT NULL,
            embedding TEXT NOT NULL,
            file_hash TEXT NOT NULL
        )
    ''')
    
    conn.commit()
    conn.close()

def index_folder(folder_path: str, db_path: str) -> int:
    """Index all text files in a folder."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    indexed_count = 0
    folder = Path(folder_path)
    
    if not folder.exists():
        print(f"Folder {folder_path} does not exist.")
        return 0
    
    for file_path in folder.glob('*.txt'):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
            
            file_hash = hashlib.md5(content.encode()).hexdigest()
            embedding = get_simple_embedding(content)
            embedding_json = json.dumps(embedding)
            
            cursor.execute('''
                INSERT OR REPLACE INTO documents (filename, content, embedding, file_hash)
                VALUES (?, ?, ?, ?)
            ''', (file_path.name, content, embedding_json, file_hash))
            
            indexed_count += 1
            print(f"Indexed: {file_path.name}")
        except Exception as e:
            print(f"Error indexing {file_path.name}: {e}")
    
    conn.commit()
    conn.close()
    return indexed_count

def search_documents(query: str, db_path: str, top_k: int = 3) -> List[Tuple[str, float, str]]:
    """Search documents by semantic similarity to query."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    query_embedding = get_simple_embedding(query)
    
    cursor.execute('SELECT filename, content, embedding FROM documents')
    results = []
    
    for filename, content, embedding_json in cursor.fetchall():
        embedding = json.loads(embedding_json)
        similarity = cosine_similarity(query_embedding, embedding)
        results.append((filename, similarity, content))
    
    conn.close()
    
    results.sort(key=lambda x: x[1], reverse=True)
    return results[:top_k]

def answer_question(question: str, db_path: str) -> str:
    """Answer a question by searching relevant documents."""
    results = search_documents(question, db_path, top_k=3)
    
    if not results:
        return "No relevant documents found."
    
    answer = "Based on the indexed documents:\n\n"
    for filename, similarity, content in results:
        snippet = content[:300] + "..." if len(content) > 300 else content
        answer += f"From {filename} (relevance: {similarity:.2f}):\n{snippet}\n\n"
    
    return answer

def main():
    """Main program loop."""
    db_path = "documents.db"
    
    init_database(db_path)
    
    print("Text File Indexer and Question Answerer")
    print("======================================")
    
    while True:
        print("\nOptions:")
        print("1. Index a folder")
        print("2. Ask a question")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            folder_path = input("Enter folder path: ").strip()
            count = index_folder(folder_path, db_path)
            print(f"\nIndexed {count} files.")
        
        elif choice == '2':
            question = input("Enter your question: ").strip()
            if question:
                answer = answer_question(question, db_path)
                print(f"\n{answer}")
            else:
                print("Question cannot be empty.")
        
        elif choice == '3':
            print("Exiting...")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

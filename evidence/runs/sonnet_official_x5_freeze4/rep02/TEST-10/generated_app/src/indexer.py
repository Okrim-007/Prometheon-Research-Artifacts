from pathlib import Path
import sqlite3
from src.database import init_db, get_connection
from src.embeddings import generate_embedding
from src.chunker import chunk_text
from src.config import DB_PATH

def index_folder(folder_path):
    folder = Path(folder_path)
    
    if not folder.exists() or not folder.is_dir():
        print(f"Error: {folder_path} is not a valid directory")
        return
    
    init_db()
    
    text_extensions = {'.txt', '.md', '.py', '.js', '.java', '.c', '.cpp', '.h', '.json', '.xml', '.html', '.css'}
    files = [f for f in folder.rglob('*') if f.is_file() and f.suffix.lower() in text_extensions]
    
    if not files:
        print(f"No text files found in {folder_path}")
        return
    
    print(f"Found {len(files)} files to index")
    
    conn = get_connection()
    cursor = conn.cursor()
    
    indexed_count = 0
    skipped_count = 0
    
    for file_path in files:
        try:
            cursor.execute("SELECT id FROM documents WHERE filepath = ?", (str(file_path),))
            existing = cursor.fetchone()
            
            if existing:
                skipped_count += 1
                continue
            
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            if not content.strip():
                skipped_count += 1
                continue
            
            cursor.execute(
                "INSERT INTO documents (filepath, filename, content) VALUES (?, ?, ?)",
                (str(file_path), file_path.name, content)
            )
            document_id = cursor.lastrowid
            
            chunks = chunk_text(content)
            
            for idx, chunk in enumerate(chunks):
                embedding_blob = generate_embedding(chunk)
                cursor.execute(
                    "INSERT INTO chunks (document_id, content, chunk_index, embedding_blob) VALUES (?, ?, ?, ?)",
                    (document_id, chunk, idx, embedding_blob)
                )
            
            indexed_count += 1
            print(f"Indexed: {file_path.name} ({len(chunks)} chunks)")
            
        except Exception as e:
            print(f"Error indexing {file_path}: {e}")
            skipped_count += 1
    
    conn.commit()
    conn.close()
    
    print(f"\nIndexing complete: {indexed_count} files indexed, {skipped_count} skipped")

import os
from datetime import datetime
from src.database import get_connection, init_db
from src.embeddings import generate_embedding
from src.chunker import chunk_text
from src.config import CHUNK_SIZE, CHUNK_OVERLAP

def index_folder(folder_path):
    init_db()
    
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return
    
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a directory.")
        return
    
    conn = get_connection()
    cursor = conn.cursor()
    
    indexed_count = 0
    skipped_count = 0
    
    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            if filename.endswith(('.txt', '.md', '.py', '.json', '.csv')):
                filepath = os.path.join(root, filename)
                
                cursor.execute("SELECT id FROM documents WHERE filepath = ?", (filepath,))
                existing = cursor.fetchone()
                
                if existing:
                    skipped_count += 1
                    continue
                
                try:
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    cursor.execute(
                        "INSERT INTO documents (filepath, filename, content) VALUES (?, ?, ?)",
                        (filepath, filename, content)
                    )
                    document_id = cursor.lastrowid
                    
                    chunks = chunk_text(content, CHUNK_SIZE, CHUNK_OVERLAP)
                    
                    for chunk_index, chunk_content in enumerate(chunks):
                        embedding_blob = generate_embedding(chunk_content)
                        cursor.execute(
                            "INSERT INTO chunks (document_id, content, chunk_index, embedding_blob) VALUES (?, ?, ?, ?)",
                            (document_id, chunk_content, chunk_index, embedding_blob)
                        )
                    
                    indexed_count += 1
                    print(f"Indexed: {filepath} ({len(chunks)} chunks)")
                    
                except Exception as e:
                    print(f"Error indexing {filepath}: {e}")
    
    conn.commit()
    conn.close()
    
    print(f"\nIndexing complete. Indexed: {indexed_count}, Skipped: {skipped_count}")

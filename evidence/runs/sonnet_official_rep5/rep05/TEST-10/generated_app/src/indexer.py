import os
import json
from src.database import init_db, get_connection
from src.embeddings import generate_embedding
from src.chunker import chunk_text
from src.config import DB_PATH

def index_folder(folder_path):
    if not os.path.exists(folder_path):
        print(f"Error: Folder '{folder_path}' does not exist.")
        return
    
    if not os.path.isdir(folder_path):
        print(f"Error: '{folder_path}' is not a directory.")
        return
    
    init_db()
    
    indexed_count = 0
    error_count = 0
    
    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            if filename.endswith(('.txt', '.md', '.py', '.json', '.csv', '.log')):
                file_path = os.path.join(root, filename)
                
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        content = f.read()
                    
                    if not content.strip():
                        continue
                    
                    conn = get_connection()
                    cursor = conn.cursor()
                    
                    cursor.execute('INSERT INTO documents (file_path, content) VALUES (?, ?)', 
                                   (file_path, content))
                    document_id = cursor.lastrowid
                    
                    chunks = chunk_text(content)
                    
                    for chunk_index, chunk in enumerate(chunks):
                        embedding = generate_embedding(chunk)
                        embedding_json = json.dumps(embedding)
                        
                        cursor.execute('''
                            INSERT INTO embeddings (document_id, chunk_text, chunk_index, embedding)
                            VALUES (?, ?, ?, ?)
                        ''', (document_id, chunk, chunk_index, embedding_json))
                    
                    conn.commit()
                    conn.close()
                    
                    indexed_count += 1
                    print(f"Indexed: {file_path} ({len(chunks)} chunks)")
                    
                except Exception as e:
                    error_count += 1
                    print(f"Error indexing {file_path}: {e}")
    
    print(f"\nIndexing complete: {indexed_count} files indexed, {error_count} errors.")

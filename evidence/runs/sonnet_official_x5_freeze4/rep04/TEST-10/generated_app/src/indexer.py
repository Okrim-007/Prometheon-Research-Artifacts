import os
import json
from typing import List
from src.database import Database
from src.embeddings import EmbeddingModel
from src.chunker import chunk_text

def index_folder(folder_path: str, db_path: str, embedding_model: EmbeddingModel):
    """
    Recursively scan folder for .txt files and index them.
    """
    db = Database(db_path)
    db.connect()
    
    txt_files = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith('.txt'):
                txt_files.append(os.path.join(root, file))
    
    print(f"Found {len(txt_files)} .txt files")
    
    for file_path in txt_files:
        try:
            # Check if already indexed
            existing = db.fetch_one(
                "SELECT id FROM documents WHERE file_path = ?",
                (file_path,)
            )
            
            if existing:
                print(f"Skipping already indexed: {file_path}")
                continue
            
            # Read file
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            if not content.strip():
                print(f"Skipping empty file: {file_path}")
                continue
            
            # Insert document
            cursor = db.execute(
                "INSERT INTO documents (file_path) VALUES (?)",
                (file_path,)
            )
            document_id = cursor.lastrowid
            
            # Chunk text
            chunks = chunk_text(content)
            print(f"Processing {file_path}: {len(chunks)} chunks")
            
            # Generate embeddings and store chunks
            for i, chunk in enumerate(chunks):
                embedding = embedding_model.generate_embedding(chunk)
                embedding_json = json.dumps(embedding)
                
                db.execute(
                    "INSERT INTO chunks (document_id, chunk_index, text, embedding) VALUES (?, ?, ?, ?)",
                    (document_id, i, chunk, embedding_json)
                )
            
        except Exception as e:
            print(f"Error processing {file_path}: {e}")
            continue
    
    db.close()

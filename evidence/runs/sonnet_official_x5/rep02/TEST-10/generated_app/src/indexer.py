"""Document indexing: scanning, chunking, embedding, and storage."""

import os
from pathlib import Path
from datetime import datetime
from src.database import init_db, get_connection
from src.embeddings import EmbeddingModel
from src.chunker import chunk_text
from src.config import DB_PATH


def index_folder(folder_path):
    """Index all text files in a folder.
    
    Args:
        folder_path: Path to the folder to index
    
    Returns:
        Number of documents indexed
    """
    folder = Path(folder_path)
    
    if not folder.exists():
        raise ValueError(f"Folder does not exist: {folder_path}")
    
    if not folder.is_dir():
        raise ValueError(f"Path is not a directory: {folder_path}")
    
    # Initialize database
    init_db()
    
    # Initialize embedding model
    print("Loading embedding model...")
    model = EmbeddingModel()
    
    # Supported text file extensions
    text_extensions = {'.txt', '.md', '.py', '.js', '.java', '.c', '.cpp', '.h', '.cs', '.json', '.xml', '.html', '.css', '.sql'}
    
    # Find all text files
    text_files = []
    for root, dirs, files in os.walk(folder):
        for file in files:
            file_path = Path(root) / file
            if file_path.suffix.lower() in text_extensions:
                text_files.append(file_path)
    
    if not text_files:
        print(f"No text files found in {folder_path}")
        return 0
    
    print(f"Found {len(text_files)} text files to index")
    
    conn = get_connection()
    cursor = conn.cursor()
    
    indexed_count = 0
    
    for file_path in text_files:
        try:
            # Read file content
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            if not content.strip():
                continue
            
            # Check if already indexed
            cursor.execute(
                "SELECT id FROM documents WHERE filepath = ?",
                (str(file_path),)
            )
            existing = cursor.fetchone()
            
            if existing:
                # Delete old chunks
                cursor.execute(
                    "DELETE FROM chunks WHERE document_id = ?",
                    (existing[0],)
                )
                # Update document
                cursor.execute(
                    "UPDATE documents SET content = ?, indexed_at = ? WHERE id = ?",
                    (content, datetime.now(), existing[0])
                )
                document_id = existing[0]
            else:
                # Insert new document
                cursor.execute(
                    "INSERT INTO documents (filepath, filename, content) VALUES (?, ?, ?)",
                    (str(file_path), file_path.name, content)
                )
                document_id = cursor.lastrowid
            
            # Chunk the content
            chunks = chunk_text(content)
            
            if not chunks:
                continue
            
            # Generate embeddings for all chunks
            embeddings = model.encode_batch(chunks)
            
            # Store chunks with embeddings
            for idx, (chunk, embedding) in enumerate(zip(chunks, embeddings)):
                embedding_blob = model.serialize_embedding(embedding)
                cursor.execute(
                    "INSERT INTO chunks (document_id, content, chunk_index, embedding_blob) VALUES (?, ?, ?, ?)",
                    (document_id, chunk, idx, embedding_blob)
                )
            
            conn.commit()
            indexed_count += 1
            print(f"Indexed: {file_path.name} ({len(chunks)} chunks)")
            
        except Exception as e:
            print(f"Error indexing {file_path}: {e}")
            continue
    
    conn.close()
    print(f"\nIndexing complete. Indexed {indexed_count} documents.")
    return indexed_count

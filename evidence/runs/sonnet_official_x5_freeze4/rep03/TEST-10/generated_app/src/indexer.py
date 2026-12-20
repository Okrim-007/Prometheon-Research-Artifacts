"""Folder scanning, file reading, chunking orchestration, and batch indexing."""

import os
from pathlib import Path
from typing import List, Tuple

from src.database import Database, init_database, store_document, store_chunk
from src.embeddings import generate_embedding
from src.chunker import chunk_text, ChunkConfig
from src.config import DB_PATH, MODEL_NAME, CHUNK_SIZE, CHUNK_OVERLAP


def process_file(file_path: str, db: Database, config: ChunkConfig, model_name: str) -> Tuple[int, int]:
    """Process a single file: read, chunk, embed, and store.
    
    Args:
        file_path: Path to the file
        db: Database connection
        config: Chunking configuration
        model_name: Name of the embedding model
        
    Returns:
        Tuple of (document_id, number_of_chunks)
    """
    try:
        # Read file content
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        if not content.strip():
            print(f"Skipping empty file: {file_path}")
            return (0, 0)
        
        # Store document
        doc_id = store_document(db, file_path, content)
        
        # Chunk the content
        chunks = chunk_text(content, config)
        
        # Generate embeddings and store chunks
        for idx, chunk in enumerate(chunks):
            embedding = generate_embedding(chunk, model_name)
            store_chunk(db, doc_id, idx, chunk, embedding)
        
        return (doc_id, len(chunks))
    
    except Exception as e:
        print(f"Error processing file {file_path}: {e}")
        return (0, 0)


def index_folder(folder_path: str) -> None:
    """Index all text files in a folder.
    
    Args:
        folder_path: Path to the folder to index
    """
    # Initialize database
    init_database(DB_PATH)
    
    # Create chunking configuration
    config = ChunkConfig(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    
    # Collect all text files
    folder = Path(folder_path)
    if not folder.exists():
        print(f"Error: Folder does not exist: {folder_path}")
        return
    
    # Supported text file extensions
    text_extensions = {'.txt', '.md', '.py', '.js', '.java', '.c', '.cpp', '.h', 
                      '.cs', '.rb', '.go', '.rs', '.php', '.html', '.css', '.json', 
                      '.xml', '.yaml', '.yml', '.toml', '.ini', '.cfg', '.conf'}
    
    files = []
    for root, _, filenames in os.walk(folder):
        for filename in filenames:
            file_path = os.path.join(root, filename)
            ext = Path(filename).suffix.lower()
            if ext in text_extensions:
                files.append(file_path)
    
    # Sort files for deterministic processing
    files.sort()
    
    if not files:
        print(f"No text files found in: {folder_path}")
        return
    
    print(f"Found {len(files)} files to index")
    
    # Process files
    with Database(DB_PATH) as db:
        total_chunks = 0
        processed_files = 0
        
        for file_path in files:
            print(f"Processing: {file_path}")
            doc_id, num_chunks = process_file(file_path, db, config, MODEL_NAME)
            
            if doc_id > 0:
                processed_files += 1
                total_chunks += num_chunks
                print(f"  -> Indexed {num_chunks} chunks")
        
        db.commit()
    
    print(f"\nIndexing complete:")
    print(f"  Files processed: {processed_files}")
    print(f"  Total chunks: {total_chunks}")

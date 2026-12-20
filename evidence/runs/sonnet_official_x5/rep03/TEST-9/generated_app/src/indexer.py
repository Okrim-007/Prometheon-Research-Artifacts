import os
from src.models import DocumentModel, DocumentChunkModel
from src.text_processor import extract_text, chunk_text
from src.hash_utils import compute_file_hash


def index_file(file_path):
    if not os.path.isfile(file_path):
        return None
    
    # Check file extension
    _, ext = os.path.splitext(file_path)
    if ext.lower() not in ['.txt', '.md']:
        print(f"Skipping unsupported file type: {file_path}")
        return None
    
    # Compute file hash
    file_hash = compute_file_hash(file_path)
    file_size = os.path.getsize(file_path)
    
    # Check if already indexed
    doc_model = DocumentModel()
    existing_doc = doc_model.get_by_hash(file_hash)
    if existing_doc:
        print(f"File already indexed (duplicate): {file_path}")
        return existing_doc['id']
    
    # Extract text
    try:
        text = extract_text(file_path)
    except Exception as e:
        print(f"Error extracting text from {file_path}: {e}")
        return None
    
    if not text.strip():
        print(f"No text content in file: {file_path}")
        return None
    
    # Create document record
    doc_id = doc_model.create(file_path, file_hash, file_size)
    if not doc_id:
        print(f"Failed to create document record for: {file_path}")
        return None
    
    # Chunk text
    chunks = chunk_text(text)
    
    # Store chunks
    chunk_model = DocumentChunkModel()
    for i, chunk in enumerate(chunks):
        chunk_model.create(doc_id, i, chunk)
    
    return doc_id


def index_directory(dir_path, recursive=False):
    if not os.path.isdir(dir_path):
        return 0
    
    count = 0
    
    if recursive:
        for root, dirs, files in os.walk(dir_path):
            for filename in files:
                file_path = os.path.join(root, filename)
                if index_file(file_path):
                    count += 1
    else:
        for filename in os.listdir(dir_path):
            file_path = os.path.join(dir_path, filename)
            if os.path.isfile(file_path):
                if index_file(file_path):
                    count += 1
    
    return count

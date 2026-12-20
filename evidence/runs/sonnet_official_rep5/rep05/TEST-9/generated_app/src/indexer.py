import os
import hashlib
from typing import List, Tuple
from src.models import DocumentModel, DocumentChunkModel
from src.text_extractor import extract_text

def compute_file_hash(file_path: str) -> str:
    """Compute SHA256 hash of file."""
    sha256_hash = hashlib.sha256()
    with open(file_path, 'rb') as f:
        for byte_block in iter(lambda: f.read(4096), b''):
            sha256_hash.update(byte_block)
    return sha256_hash.hexdigest()

def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
    """Split text into overlapping chunks."""
    if len(text) <= chunk_size:
        return [text]
    
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk)
        start += chunk_size - overlap
    
    return chunks

def index_file(file_path: str) -> Tuple[bool, str]:
    """Index a single file."""
    try:
        if not os.path.exists(file_path):
            return False, f"File not found: {file_path}"
        
        file_path = os.path.abspath(file_path)
        file_size = os.path.getsize(file_path)
        file_hash = compute_file_hash(file_path)
        
        existing = DocumentModel.get_by_path(file_path)
        if existing and existing['file_hash'] == file_hash:
            return False, f"File already indexed with same content: {file_path}"
        
        if existing:
            DocumentModel.delete_by_path(file_path)
        
        text = extract_text(file_path)
        chunks = chunk_text(text)
        
        doc_id = DocumentModel.create(file_path, file_hash, file_size)
        
        for idx, chunk in enumerate(chunks):
            DocumentChunkModel.create(doc_id, idx, chunk)
        
        return True, f"Indexed {file_path} ({len(chunks)} chunks)"
    
    except PermissionError:
        return False, f"Permission denied: {file_path}"
    except ValueError as e:
        return False, str(e)
    except Exception as e:
        return False, f"Error indexing {file_path}: {str(e)}"

def index_directory(dir_path: str, recursive: bool = False) -> List[Tuple[bool, str]]:
    """Index all supported files in a directory."""
    results = []
    supported_extensions = {'.txt', '.md', '.pdf'}
    
    try:
        if recursive:
            for root, dirs, files in os.walk(dir_path):
                for file in files:
                    _, ext = os.path.splitext(file)
                    if ext.lower() in supported_extensions:
                        file_path = os.path.join(root, file)
                        results.append(index_file(file_path))
        else:
            for item in os.listdir(dir_path):
                item_path = os.path.join(dir_path, item)
                if os.path.isfile(item_path):
                    _, ext = os.path.splitext(item)
                    if ext.lower() in supported_extensions:
                        results.append(index_file(item_path))
    
    except PermissionError:
        results.append((False, f"Permission denied: {dir_path}"))
    except Exception as e:
        results.append((False, f"Error accessing directory {dir_path}: {str(e)}"))
    
    return results

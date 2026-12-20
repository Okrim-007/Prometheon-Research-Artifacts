import hashlib
import os
from typing import List, Tuple
from src.models import DocumentModel, DocumentChunkModel

CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

def compute_hash(content: str) -> str:
    """Compute SHA256 hash of content."""
    return hashlib.sha256(content.encode('utf-8')).hexdigest()

def extract_text(filepath: str) -> str:
    """Extract text from a file."""
    ext = os.path.splitext(filepath)[1].lower()
    
    if ext in ['.txt', '.md']:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    elif ext == '.pdf':
        try:
            import pypdf
            with open(filepath, 'rb') as f:
                reader = pypdf.PdfReader(f)
                text = ''
                for page in reader.pages:
                    text += page.extract_text() + '\n'
                return text
        except ImportError:
            raise ValueError('PDF support requires pypdf library')
    else:
        raise ValueError(f'Unsupported file type: {ext}')

def chunk_text(text: str) -> List[str]:
    """Split text into overlapping chunks."""
    if len(text) <= CHUNK_SIZE:
        return [text]
    
    chunks = []
    start = 0
    while start < len(text):
        end = start + CHUNK_SIZE
        chunk = text[start:end]
        chunks.append(chunk)
        start += CHUNK_SIZE - CHUNK_OVERLAP
    
    return chunks

def process_document(filepath: str) -> Tuple[int, int]:
    """Process a document: extract, hash, chunk, and store.
    
    Returns:
        Tuple of (document_id, num_chunks)
    """
    if not os.path.exists(filepath):
        raise FileNotFoundError(f'File not found: {filepath}')
    
    # Extract text
    text = extract_text(filepath)
    
    # Compute hash
    content_hash = compute_hash(text)
    
    # Check for duplicates
    existing = DocumentModel.get_by_hash(content_hash)
    if existing:
        raise ValueError(f'Document with same content already indexed: {existing["filepath"]}')
    
    # Create document record
    doc_id = DocumentModel.create(filepath, content_hash)
    
    # Chunk and store
    chunks = chunk_text(text)
    for idx, chunk in enumerate(chunks):
        DocumentChunkModel.create(doc_id, idx, chunk)
    
    return doc_id, len(chunks)

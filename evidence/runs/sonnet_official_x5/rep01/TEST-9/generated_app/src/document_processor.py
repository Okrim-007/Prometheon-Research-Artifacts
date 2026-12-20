import hashlib
import os
from pathlib import Path
from typing import List
from src.models import DocumentModel, DocumentChunkModel

def compute_hash(file_path: str) -> str:
    """Compute SHA256 hash of file content."""
    sha256 = hashlib.sha256()
    with open(file_path, 'rb') as f:
        while chunk := f.read(8192):
            sha256.update(chunk)
    return sha256.hexdigest()

def extract_text(file_path: str) -> str:
    """Extract text from supported file formats."""
    path = Path(file_path)
    suffix = path.suffix.lower()
    
    if suffix in ['.txt', '.md']:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    elif suffix == '.pdf':
        try:
            import pypdf
            with open(file_path, 'rb') as f:
                reader = pypdf.PdfReader(f)
                text = []
                for page in reader.pages:
                    text.append(page.extract_text())
                return '\n'.join(text)
        except ImportError:
            return f"[PDF support requires pypdf library. File: {file_path}]"
        except Exception as e:
            return f"[Error extracting PDF: {str(e)}]"
    else:
        return f"[Unsupported file format: {suffix}]"

def chunk_text(text: str, max_chunk_size: int = 1000) -> List[str]:
    """Split text into chunks at sentence or paragraph boundaries."""
    if not text or len(text) <= max_chunk_size:
        return [text] if text else []
    
    chunks = []
    paragraphs = text.split('\n\n')
    current_chunk = []
    current_size = 0
    
    for para in paragraphs:
        para = para.strip()
        if not para:
            continue
        
        para_size = len(para)
        
        if current_size + para_size + 2 <= max_chunk_size:
            current_chunk.append(para)
            current_size += para_size + 2
        else:
            if current_chunk:
                chunks.append('\n\n'.join(current_chunk))
            
            if para_size > max_chunk_size:
                sentences = para.replace('. ', '.\n').split('\n')
                temp_chunk = []
                temp_size = 0
                for sent in sentences:
                    sent = sent.strip()
                    if not sent:
                        continue
                    sent_size = len(sent)
                    if temp_size + sent_size + 1 <= max_chunk_size:
                        temp_chunk.append(sent)
                        temp_size += sent_size + 1
                    else:
                        if temp_chunk:
                            chunks.append(' '.join(temp_chunk))
                        temp_chunk = [sent]
                        temp_size = sent_size
                if temp_chunk:
                    chunks.append(' '.join(temp_chunk))
                current_chunk = []
                current_size = 0
            else:
                current_chunk = [para]
                current_size = para_size
    
    if current_chunk:
        chunks.append('\n\n'.join(current_chunk))
    
    return chunks

def process_document(file_path: str) -> bool:
    """Process and index a document."""
    if not os.path.exists(file_path):
        print(f"Error: File not found: {file_path}")
        return False
    
    file_path = os.path.abspath(file_path)
    file_size = os.path.getsize(file_path)
    file_hash = compute_hash(file_path)
    
    existing = DocumentModel.get_by_path(file_path)
    if existing:
        if existing[2] == file_hash:
            print(f"Document already indexed: {file_path}")
            return True
        else:
            print(f"Document modified, re-indexing: {file_path}")
            DocumentModel.delete(existing[0])
    
    duplicate = DocumentModel.get_by_hash(file_hash)
    if duplicate:
        print(f"Duplicate content already indexed as: {duplicate[1]}")
        return False
    
    text = extract_text(file_path)
    if not text or text.startswith('['):
        print(f"Warning: Could not extract text from {file_path}")
        if text:
            print(f"  {text}")
        return False
    
    chunks = chunk_text(text)
    if not chunks:
        print(f"Warning: No content chunks generated from {file_path}")
        return False
    
    doc_id = DocumentModel.create(file_path, file_hash, file_size)
    
    for idx, chunk in enumerate(chunks):
        DocumentChunkModel.create(doc_id, idx, chunk)
    
    print(f"Indexed: {file_path} ({len(chunks)} chunks)")
    return True

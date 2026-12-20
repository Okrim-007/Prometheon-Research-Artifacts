import os
from typing import Optional

def extract_text(file_path: str) -> str:
    """Extract text from supported file formats."""
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()
    
    if ext in ['.txt', '.md']:
        return _extract_text_plain(file_path)
    elif ext == '.pdf':
        return _extract_text_pdf(file_path)
    else:
        raise ValueError(f"Unsupported file format: {ext}")

def _extract_text_plain(file_path: str) -> str:
    """Extract text from plain text files."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except UnicodeDecodeError:
        with open(file_path, 'r', encoding='latin-1') as f:
            return f.read()

def _extract_text_pdf(file_path: str) -> str:
    """Extract text from PDF files if pypdf is available."""
    try:
        from pypdf import PdfReader
        reader = PdfReader(file_path)
        text_parts = []
        for page in reader.pages:
            text_parts.append(page.extract_text())
        return '\n'.join(text_parts)
    except ImportError:
        raise ValueError("PDF support requires pypdf library. Install with: pip install pypdf")

"""Configuration constants for the RAG system."""
import os
from pathlib import Path

# Database configuration
DB_PATH = Path(os.getenv('RAG_DB_PATH', 'rag_database.db'))

# Chunking configuration
CHUNK_SIZE = int(os.getenv('CHUNK_SIZE', '500'))
CHUNK_OVERLAP = int(os.getenv('CHUNK_OVERLAP', '50'))

# Query configuration
TOP_K = int(os.getenv('TOP_K', '5'))

# Embedding model configuration
EMBEDDING_MODEL = os.getenv('EMBEDDING_MODEL', 'all-MiniLM-L6-v2')

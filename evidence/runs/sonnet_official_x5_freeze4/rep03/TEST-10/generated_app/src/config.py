"""Configuration constants for the RAG application."""

import os
from pathlib import Path

# Database configuration
DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'rag.db')

# Embedding model configuration
MODEL_NAME = 'all-MiniLM-L6-v2'

# Chunking configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Query configuration
TOP_K_RESULTS = 5

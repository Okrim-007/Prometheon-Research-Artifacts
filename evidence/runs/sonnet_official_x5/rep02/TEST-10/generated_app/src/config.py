"""Configuration constants for the document indexing and query system."""

from pathlib import Path

# Database configuration
DB_PATH = Path("document_index.db")

# Chunking configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50

# Query configuration
TOP_K_RESULTS = 5

# Model configuration
MODEL_NAME = "all-MiniLM-L6-v2"

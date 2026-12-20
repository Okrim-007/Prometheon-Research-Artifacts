"""Configuration constants for the RAG application."""
import pathlib

DB_PATH = pathlib.Path("rag_database.db")
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K = 5
EMBEDDING_MODEL = "all-MiniLM-L6-v2"

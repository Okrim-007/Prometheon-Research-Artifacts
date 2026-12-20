import os

DB_PATH = os.path.join(os.getcwd(), "rag_index.db")
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K_RESULTS = 5
MODEL_NAME = "all-MiniLM-L6-v2"

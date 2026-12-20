import os

DB_PATH = os.path.join(os.path.dirname(__file__), '..', 'knowledge_base.db')
CHUNK_SIZE = 500
CHUNK_OVERLAP = 50
TOP_K_RESULTS = 5
EMBEDDING_DIM = 128

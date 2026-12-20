import os
from pathlib import Path

DB_PATH = os.path.join(os.path.expanduser('~'), '.prometheon', 'documents.db')
CHUNK_SIZE = 500
TOP_K_RESULTS = 5
SUPPORTED_EXTENSIONS = {'.txt', '.md', '.log'}

os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

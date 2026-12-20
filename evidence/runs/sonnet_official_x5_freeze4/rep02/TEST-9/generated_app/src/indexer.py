import os
from src.database import get_connection
from src.models import Document, Chunk
from src.text_processor import TextProcessor
from src.config import Config

class DocumentIndexer:
    def __init__(self):
        self.processor = TextProcessor()
    
    def index_directory(self, directory):
        stats = {
            'documents_processed': 0,
            'documents_indexed': 0,
            'chunks_created': 0,
            'duplicates_skipped': 0
        }
        
        for root, dirs, files in os.walk(directory):
            for file in files:
                ext = os.path.splitext(file)[1].lower()
                if ext in Config.SUPPORTED_EXTENSIONS:
                    file_path = os.path.join(root, file)
                    stats['documents_processed'] += 1
                    try:
                        result = self.index_file(file_path)
                        if result['indexed']:
                            stats['documents_indexed'] += 1
                            stats['chunks_created'] += result['chunks_created']
                        else:
                            stats['duplicates_skipped'] += 1
                    except Exception as e:
                        print(f"Error indexing {file_path}: {e}")
        
        return stats
    
    def index_file(self, file_path):
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        file_hash = self.processor.compute_hash(content)
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute(
            "SELECT id FROM documents WHERE file_hash = ?",
            (file_hash,)
        )
        existing = cursor.fetchone()
        
        if existing:
            conn.close()
            return {'indexed': False, 'chunks_created': 0}
        
        cursor.execute(
            "INSERT INTO documents (file_path, file_hash) VALUES (?, ?)",
            (file_path, file_hash)
        )
        document_id = cursor.lastrowid
        
        chunks = self.processor.chunk_text(content)
        chunks_created = 0
        
        for position, chunk_text in enumerate(chunks):
            keywords = self.processor.extract_keywords(chunk_text)
            keywords_str = ' '.join(keywords)
            
            cursor.execute(
                "INSERT INTO chunks (document_id, content, position, keywords) VALUES (?, ?, ?, ?)",
                (document_id, chunk_text, position, keywords_str)
            )
            chunks_created += 1
        
        conn.commit()
        conn.close()
        
        return {'indexed': True, 'chunks_created': chunks_created}

from typing import List, Dict, Any

from src.database import get_connection
from src.config import DATABASE_PATH

def list_documents() -> List[Dict[str, Any]]:
    conn = get_connection(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, file_path, indexed_at FROM Document ORDER BY indexed_at DESC")
    rows = cursor.fetchall()
    
    documents = []
    for row in rows:
        documents.append({
            'id': row['id'],
            'file_path': row['file_path'],
            'indexed_at': row['indexed_at']
        })
    
    return documents

def remove_document(file_path: str) -> bool:
    conn = get_connection(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM Document WHERE file_path = ?", (file_path,))
    doc = cursor.fetchone()
    
    if not doc:
        return False
    
    cursor.execute("DELETE FROM Document WHERE id = ?", (doc['id'],))
    conn.commit()
    return True

def clear_index() -> None:
    conn = get_connection(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM QueryResult")
    cursor.execute("DELETE FROM Query")
    cursor.execute("DELETE FROM DocumentChunk")
    cursor.execute("DELETE FROM Document")
    conn.commit()

def get_statistics() -> Dict[str, Any]:
    conn = get_connection(DATABASE_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) as count FROM Document")
    doc_count = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM DocumentChunk")
    chunk_count = cursor.fetchone()['count']
    
    cursor.execute("SELECT COUNT(*) as count FROM Query")
    query_count = cursor.fetchone()['count']
    
    return {
        'documents': doc_count,
        'chunks': chunk_count,
        'queries': query_count
    }

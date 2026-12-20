from src.database import get_connection
import sqlite3


class DocumentModel:
    def create(self, file_path, file_hash, file_size):
        conn = get_connection()
        cursor = conn.cursor()
        try:
            cursor.execute(
                'INSERT INTO documents (file_path, file_hash, file_size) VALUES (?, ?, ?)',
                (file_path, file_hash, file_size)
            )
            conn.commit()
            doc_id = cursor.lastrowid
            conn.close()
            return doc_id
        except sqlite3.IntegrityError:
            conn.close()
            return None
    
    def get_by_id(self, doc_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents WHERE id = ?', (doc_id,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_by_path(self, file_path):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents WHERE file_path = ?', (file_path,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def get_by_hash(self, file_hash):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents WHERE file_hash = ?', (file_hash,))
        row = cursor.fetchone()
        conn.close()
        return dict(row) if row else None
    
    def delete(self, doc_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM document_chunks WHERE document_id = ?', (doc_id,))
        cursor.execute('DELETE FROM documents WHERE id = ?', (doc_id,))
        conn.commit()
        conn.close()
    
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM documents ORDER BY indexed_at DESC')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]


class DocumentChunkModel:
    def create(self, document_id, chunk_index, chunk_text, embedding_vector=None):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO document_chunks (document_id, chunk_index, chunk_text, embedding_vector) VALUES (?, ?, ?, ?)',
            (document_id, chunk_index, chunk_text, embedding_vector)
        )
        conn.commit()
        chunk_id = cursor.lastrowid
        conn.close()
        return chunk_id
    
    def get_by_document(self, document_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM document_chunks WHERE document_id = ? ORDER BY chunk_index',
            (document_id,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM document_chunks')
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]
    
    def search_by_text(self, search_terms):
        conn = get_connection()
        cursor = conn.cursor()
        
        # Build LIKE query for each term
        conditions = []
        params = []
        for term in search_terms:
            conditions.append('chunk_text LIKE ?')
            params.append(f'%{term}%')
        
        query = f"SELECT * FROM document_chunks WHERE {' OR '.join(conditions)}"
        cursor.execute(query, params)
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]


class QueryModel:
    def create(self, query_text, result_count):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO queries (query_text, result_count) VALUES (?, ?)',
            (query_text, result_count)
        )
        conn.commit()
        query_id = cursor.lastrowid
        conn.close()
        return query_id
    
    def get_recent(self, limit=10):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT * FROM queries ORDER BY executed_at DESC LIMIT ?',
            (limit,)
        )
        rows = cursor.fetchall()
        conn.close()
        return [dict(row) for row in rows]

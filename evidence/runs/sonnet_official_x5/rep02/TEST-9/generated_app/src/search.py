"""Query processing and semantic search."""
import math
from collections import Counter
from typing import List

from src.database import DatabaseManager
from src.models import Query, QueryResult
from src.text_processor import extract_keywords
from src.config import Config


class SearchEngine:
    """Handles query processing and search."""
    
    def __init__(self, config: Config):
        self.config = config
        self.db_manager = DatabaseManager(config)
    
    def search(self, query_text: str, max_results: int = None) -> List[QueryResult]:
        """Search for relevant chunks.
        
        Args:
            query_text: The search query
            max_results: Maximum number of results to return
            
        Returns:
            List of QueryResult objects sorted by relevance
        """
        if max_results is None:
            max_results = self.config.max_results
        
        # Extract query keywords
        query_keywords = extract_keywords(query_text)
        
        if not query_keywords:
            print("No valid keywords in query")
            return []
        
        # Get all chunks with their keywords
        with self.db_manager.get_connection() as conn:
            cursor = conn.execute("""
                SELECT c.id, c.content, c.chunk_index, c.keywords, d.path
                FROM chunks c
                JOIN documents d ON c.document_id = d.id
            """)
            chunks = cursor.fetchall()
        
        if not chunks:
            print("No documents indexed")
            return []
        
        # Calculate TF-IDF scores
        results = []
        query_counter = Counter(query_keywords)
        total_chunks = len(chunks)
        
        # Calculate IDF for query terms
        idf = {}
        for keyword in query_keywords:
            doc_count = sum(1 for chunk in chunks if keyword in chunk['keywords'].split())
            if doc_count > 0:
                idf[keyword] = math.log(total_chunks / doc_count)
            else:
                idf[keyword] = 0
        
        # Score each chunk
        for chunk in chunks:
            chunk_keywords = chunk['keywords'].split()
            chunk_counter = Counter(chunk_keywords)
            
            # Calculate TF-IDF score
            score = 0.0
            for keyword in query_keywords:
                if keyword in chunk_counter:
                    tf = chunk_counter[keyword] / len(chunk_keywords) if chunk_keywords else 0
                    score += tf * idf.get(keyword, 0)
            
            if score > 0:
                results.append(QueryResult(
                    chunk_id=chunk['id'],
                    document_path=chunk['path'],
                    content=chunk['content'],
                    score=score,
                    chunk_index=chunk['chunk_index']
                ))
        
        # Sort by score descending
        results.sort(key=lambda x: x.score, reverse=True)
        
        return results[:max_results]
    
    def get_document_stats(self) -> dict:
        """Get statistics about indexed documents.
        
        Returns:
            Dictionary with statistics
        """
        with self.db_manager.get_connection() as conn:
            cursor = conn.execute("SELECT COUNT(*) as count FROM documents")
            doc_count = cursor.fetchone()['count']
            
            cursor = conn.execute("SELECT COUNT(*) as count FROM chunks")
            chunk_count = cursor.fetchone()['count']
            
            cursor = conn.execute("SELECT AVG(chunk_count) as avg FROM documents")
            avg_chunks = cursor.fetchone()['avg'] or 0
        
        return {
            'document_count': doc_count,
            'chunk_count': chunk_count,
            'avg_chunks_per_doc': round(avg_chunks, 2)
        }
    
    def list_documents(self) -> List[dict]:
        """List all indexed documents.
        
        Returns:
            List of document information dictionaries
        """
        with self.db_manager.get_connection() as conn:
            cursor = conn.execute("""
                SELECT id, path, indexed_at, chunk_count
                FROM documents
                ORDER BY indexed_at DESC
            """)
            return [dict(row) for row in cursor.fetchall()]

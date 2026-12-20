from typing import List
from src.database import Database
from src.models import Query, QueryResult
from src.text_processor import extract_keywords
from src.config import Config


class SearchEngine:
    """Handles search and query operations."""
    
    def __init__(self, config: Config):
        self.config = config
        self.db = Database(config)
    
    def search(self, query_text: str) -> List[QueryResult]:
        """Search for documents matching the query."""
        # Extract keywords from query
        query_keywords = extract_keywords(query_text).split()
        
        if not query_keywords:
            return []
        
        # Build search query
        cursor = self.db.conn.cursor()
        
        # Search for chunks containing any of the keywords
        results = []
        
        for keyword in query_keywords:
            cursor.execute(
                """SELECT c.id, c.document_id, c.chunk_index, c.content, c.keywords,
                          d.file_path
                   FROM chunks c
                   JOIN documents d ON c.document_id = d.id
                   WHERE c.keywords LIKE ?
                   ORDER BY c.document_id, c.chunk_index""",
                (f'%{keyword}%',)
            )
            
            for row in cursor.fetchall():
                results.append({
                    'chunk_id': row['id'],
                    'document_id': row['document_id'],
                    'file_path': row['file_path'],
                    'chunk_content': row['content'],
                    'chunk_index': row['chunk_index'],
                    'keywords': row['keywords'],
                    'matched_keyword': keyword
                })
        
        # Calculate relevance scores
        scored_results = []
        seen_chunks = set()
        
        for result in results:
            chunk_id = result['chunk_id']
            if chunk_id in seen_chunks:
                continue
            seen_chunks.add(chunk_id)
            
            # Calculate score based on keyword matches
            score = 0.0
            chunk_keywords = result['keywords'].split()
            content_lower = result['chunk_content'].lower()
            
            for qk in query_keywords:
                if qk in chunk_keywords:
                    score += 2.0
                if qk in content_lower:
                    score += 1.0
            
            scored_results.append(
                QueryResult(
                    chunk_id=result['chunk_id'],
                    document_id=result['document_id'],
                    file_path=result['file_path'],
                    chunk_content=result['chunk_content'],
                    relevance_score=score,
                    chunk_index=result['chunk_index']
                )
            )
        
        # Sort by relevance score
        scored_results.sort(key=lambda x: x.relevance_score, reverse=True)
        
        # Return top results
        return scored_results[:self.config.max_results]

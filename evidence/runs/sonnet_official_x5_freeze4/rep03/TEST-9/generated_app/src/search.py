from typing import List, Tuple
from src.models import Chunk, Document, Query, QueryResult
from src.text_processor import extract_keywords
from src.config import get_config


class SearchEngine:
    """Search engine for querying indexed documents."""
    
    def __init__(self):
        self.config = get_config()
    
    def search_chunks(self, query_text):
        """Search for chunks matching the query."""
        # Extract keywords from query
        keywords = extract_keywords(query_text)
        
        if not keywords:
            return []
        
        # Search chunks
        chunks = Chunk.search_by_keywords(keywords)
        
        # Rank results
        ranked_results = self.rank_results(query_text, keywords, chunks)
        
        # Limit results
        return ranked_results[:self.config.max_results]
    
    def rank_results(self, query_text, keywords, chunks):
        """Rank search results by relevance."""
        scored_chunks = []
        
        query_lower = query_text.lower()
        
        for chunk in chunks:
            score = 0.0
            content_lower = chunk.content.lower()
            keywords_lower = chunk.keywords.lower()
            
            # Exact phrase match (highest score)
            if query_lower in content_lower:
                score += 10.0
            
            # Keyword matches in content
            for kw in keywords:
                kw_lower = kw.lower()
                # Count occurrences
                content_count = content_lower.count(kw_lower)
                score += content_count * 2.0
                
                # Bonus for keyword in indexed keywords
                if kw_lower in keywords_lower:
                    score += 1.0
            
            # Length penalty (prefer shorter, more focused chunks)
            length_penalty = len(chunk.content) / 1000.0
            score -= length_penalty
            
            if score > 0:
                scored_chunks.append((chunk, score))
        
        # Sort by score descending
        scored_chunks.sort(key=lambda x: x[1], reverse=True)
        
        return scored_chunks
    
    def query(self, query_text):
        """Execute a query and return results with context."""
        # Record query
        query_id = Query.create(query_text)
        
        # Search
        results = self.search_chunks(query_text)
        
        # Store results
        for chunk, score in results:
            QueryResult.create(query_id, chunk.id, score)
        
        # Enrich results with document info
        enriched_results = []
        for chunk, score in results:
            doc = Document.get_by_path(
                self._get_document_path(chunk.document_id)
            )
            enriched_results.append({
                'chunk': chunk,
                'score': score,
                'document': doc
            })
        
        return enriched_results
    
    def _get_document_path(self, document_id):
        """Get document path by ID."""
        from src.database import get_connection
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT path FROM documents WHERE id = ?", (document_id,))
        row = cursor.fetchone()
        conn.close()
        return row['path'] if row else None


def search_chunks(query_text):
    """Convenience function to search chunks."""
    engine = SearchEngine()
    return engine.search_chunks(query_text)


def rank_results(query_text, keywords, chunks):
    """Convenience function to rank results."""
    engine = SearchEngine()
    return engine.rank_results(query_text, keywords, chunks)

import math
from collections import Counter
from src.database import get_connection
from src.models import QueryResult
from src.text_processor import TextProcessor
from src.config import Config

class SearchEngine:
    def __init__(self):
        self.processor = TextProcessor()
    
    def search(self, query_text):
        query_keywords = self.processor.tokenize(query_text)
        
        if not query_keywords:
            return []
        
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM chunks")
        total_chunks = cursor.fetchone()[0]
        
        if total_chunks == 0:
            conn.close()
            return []
        
        cursor.execute("""
            SELECT c.id, c.document_id, d.file_path, c.content, c.position, c.keywords
            FROM chunks c
            JOIN documents d ON c.document_id = d.id
        """)
        
        all_chunks = cursor.fetchall()
        
        scored_results = []
        
        for chunk in all_chunks:
            chunk_id, doc_id, file_path, content, position, keywords_str = chunk
            chunk_keywords = keywords_str.split() if keywords_str else []
            
            score = self._calculate_score(
                query_keywords, 
                chunk_keywords, 
                content.lower(),
                total_chunks
            )
            
            if score > 0:
                result = QueryResult(
                    chunk_id=chunk_id,
                    document_id=doc_id,
                    file_path=file_path,
                    content=content,
                    position=position,
                    score=score
                )
                scored_results.append(result)
        
        scored_results.sort(key=lambda x: x.score, reverse=True)
        top_results = scored_results[:Config.MAX_RESULTS]
        
        cursor.execute(
            "INSERT INTO queries (query_text, result_count) VALUES (?, ?)",
            (query_text, len(top_results))
        )
        conn.commit()
        conn.close()
        
        return top_results
    
    def _calculate_score(self, query_keywords, chunk_keywords, content_lower, total_chunks):
        score = 0.0
        
        chunk_keyword_counts = Counter(chunk_keywords)
        
        for qword in query_keywords:
            if qword in chunk_keywords:
                tf = chunk_keyword_counts[qword] / max(len(chunk_keywords), 1)
                score += tf * 10
            
            if qword in content_lower:
                score += content_lower.count(qword) * 2
        
        return score

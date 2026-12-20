import time
from typing import List, Tuple, Optional
from src.database import Database
from src.indexer import Indexer
from src.utils import extract_passages, calculate_relevance

class QueryEngine:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)

    def search_documents(self, keywords: List[str]) -> List[Tuple[int, str, float]]:
        """Search documents by keywords, return (doc_id, title, relevance)."""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        results = []
        cursor.execute('SELECT id, title, content FROM documents')
        rows = cursor.fetchall()
        
        for row in rows:
            doc_id, title, content = row[0], row[1], row[2]
            relevance = calculate_relevance(content, keywords)
            if relevance > 0:
                results.append((doc_id, title, relevance))
        
        return results

    def rank_results(self, results: List[Tuple[int, str, float]]) -> List[Tuple[int, str, float]]:
        """Rank search results by relevance."""
        return sorted(results, key=lambda x: x[2], reverse=True)

    def answer_question(self, question: str) -> Tuple[str, Optional[int]]:
        """Answer a question by searching documents."""
        keywords = self.indexer.tokenize(question)
        if not keywords:
            return "No valid keywords in question.", None
        
        results = self.search_documents(keywords)
        ranked = self.rank_results(results)
        
        if not ranked:
            return "No relevant documents found.", None
        
        top_doc_id, top_title, _ = ranked[0]
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT content FROM documents WHERE id = ?', (top_doc_id,))
        row = cursor.fetchone()
        
        if not row:
            return "Document not found.", None
        
        content = row[0]
        passages = extract_passages(content, keywords)
        
        if passages:
            answer = f"From '{top_title}': {passages[0]}"
        else:
            answer = f"Found document '{top_title}' but no specific passages."
        
        cursor.execute('''
            INSERT INTO query_history (question, answer, document_id)
            VALUES (?, ?, ?)
        ''', (question, answer, top_doc_id))
        conn.commit()
        
        return answer, top_doc_id

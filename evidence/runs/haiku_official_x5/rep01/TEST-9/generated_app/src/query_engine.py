import time
from typing import List, Optional
from src.database import Database
from src.indexer import Indexer
from src.document_manager import DocumentManager
from src.utils import extract_passages, rank_passages, format_answer
from src.models import QueryHistory

class QueryEngine:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)
        self.doc_manager = DocumentManager(db)
    
    def answer_question(self, question: str, document_id: Optional[int] = None) -> tuple:
        query_words = self.indexer.tokenize(question)
        
        if document_id:
            doc = self.doc_manager.get_document(document_id)
            if not doc:
                return None, None
            relevant_docs = [document_id]
        else:
            relevant_docs = self.indexer.search_index(query_words)
        
        if not relevant_docs:
            return None, None
        
        best_answer = None
        best_doc_id = None
        best_score = 0
        
        for doc_id in relevant_docs:
            doc = self.doc_manager.get_document(doc_id)
            if not doc:
                continue
            
            passages = extract_passages(doc.content, query_words)
            if not passages:
                continue
            
            ranked = rank_passages(passages, query_words)
            if ranked:
                answer = ranked[0][0]
                score = ranked[0][1]
                
                if score > best_score:
                    best_score = score
                    best_answer = answer
                    best_doc_id = doc_id
        
        if best_answer and best_doc_id:
            best_answer = format_answer(best_answer)
            self._save_query_history(question, best_answer, best_doc_id)
            return best_answer, best_doc_id
        
        return None, None
    
    def _save_query_history(self, question: str, answer: str, document_id: int):
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO query_history (question, answer, document_id)
            VALUES (?, ?, ?)
        ''', (question, answer, document_id))
        
        conn.commit()
        conn.close()
    
    def get_query_history(self, limit: int = 10) -> List[QueryHistory]:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, question, answer, document_id, created_at
            FROM query_history
            ORDER BY created_at DESC
            LIMIT ?
        ''', (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        
        history = []
        for row in rows:
            history.append(QueryHistory(
                id=row[0],
                question=row[1],
                answer=row[2],
                document_id=row[3],
                timestamp=row[4]
            ))
        
        return history

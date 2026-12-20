import time
from src.database import Database
from src.indexer import Indexer
from src.document_manager import DocumentManager
from src.utils import calculate_relevance

class QueryEngine:
    def __init__(self, db: Database, doc_manager: DocumentManager):
        self.db = db
        self.doc_manager = doc_manager
        self.indexer = Indexer(db)
    
    def answer_question(self, question: str, document_id: int) -> tuple:
        doc = self.doc_manager.get_document(document_id)
        if not doc:
            return None, 0.0
        
        doc_id, doc_name, content, created_at = doc
        query_words = self.indexer.tokenize(question)
        word_freq = self.indexer.search_index(document_id)
        relevance = calculate_relevance(query_words, word_freq)
        
        answer = self._extract_answer(question, content, query_words)
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO query_history (question, answer, document_id, relevance_score) VALUES (?, ?, ?, ?)',
            (question, answer, document_id, relevance)
        )
        conn.commit()
        conn.close()
        
        return answer, relevance
    
    def _extract_answer(self, question: str, content: str, query_words: list) -> str:
        sentences = content.split('.')
        best_sentence = ""
        best_score = 0
        
        for sentence in sentences:
            score = sum(1 for word in query_words if word in sentence.lower())
            if score > best_score:
                best_score = score
                best_sentence = sentence.strip()
        
        return best_sentence if best_sentence else "No relevant answer found."
    
    def get_query_history(self, limit: int = 10) -> list:
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'SELECT id, question, answer, document_id, relevance_score, created_at FROM query_history ORDER BY created_at DESC LIMIT ?',
            (limit,)
        )
        history = cursor.fetchall()
        conn.close()
        return history

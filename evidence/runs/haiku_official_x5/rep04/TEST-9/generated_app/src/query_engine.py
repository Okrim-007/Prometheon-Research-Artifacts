import time
from typing import List, Tuple, Optional
from src.database import Database
from src.indexer import Indexer
from src.document_manager import DocumentManager
from src.utils import calculate_relevance_score, format_answer

class QueryEngine:
    def __init__(self, db: Database, doc_manager: DocumentManager):
        self.db = db
        self.doc_manager = doc_manager
        self.indexer = Indexer(db)
        self.session_history = []

    def answer_question(self, question: str) -> Tuple[str, float]:
        """Process a question and return answer with relevance score."""
        query_words = self.indexer.tokenize(question)
        if not query_words:
            return "No valid search terms in question.", 0.0
        
        doc_scores = self.indexer.search_index(query_words)
        if not doc_scores:
            return "No documents found matching query.", 0.0
        
        best_doc_id = max(doc_scores, key=doc_scores.get)
        doc = self.doc_manager.get_document(best_doc_id)
        
        if not doc:
            return "Document not found.", 0.0
        
        content = doc[2]
        relevance = calculate_relevance_score(query_words, content)
        
        sentences = [s.strip() for s in content.split('.') if s.strip()]
        best_sentence = ""
        best_score = 0.0
        
        for sentence in sentences:
            score = calculate_relevance_score(query_words, sentence)
            if score > best_score:
                best_score = score
                best_sentence = sentence
        
        answer = format_answer(best_sentence if best_sentence else content[:200])
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO query_history (question, answer, relevance_score) VALUES (?, ?, ?)',
            (question, answer, relevance)
        )
        conn.commit()
        
        self.session_history.append((question, answer, relevance))
        return answer, relevance

    def get_query_history(self) -> List[Tuple[str, str, float]]:
        """Get query history from current session."""
        return self.session_history

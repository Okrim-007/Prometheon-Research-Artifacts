from typing import List, Tuple, Optional
from src.database import Database
from src.indexer import Indexer
from src.models import Query

class QueryEngine:
    def __init__(self, db: Database):
        self.db = db
        self.indexer = Indexer(db)

    def tokenize_question(self, question: str) -> List[str]:
        """Tokenize question into search terms."""
        return self.indexer.tokenize_text(question)

    def search_documents(self, question: str) -> List[Tuple[int, int]]:
        """Search documents for question terms. Returns (doc_id, match_count)."""
        tokens = self.tokenize_question(question)
        if not tokens:
            return []
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        placeholders = ','.join('?' * len(tokens))
        query = f'''
            SELECT document_id, COUNT(*) as match_count
            FROM document_index
            WHERE word IN ({placeholders})
            GROUP BY document_id
            ORDER BY match_count DESC
        '''
        
        cursor.execute(query, tokens)
        results = cursor.fetchall()
        return [(row[0], row[1]) for row in results]

    def extract_answer(self, content: str, question: str) -> str:
        """Extract relevant answer from document content."""
        tokens = self.tokenize_question(question)
        sentences = content.split('.')
        
        best_sentence = ""
        best_score = 0
        
        for sentence in sentences:
            score = sum(1 for token in tokens if token in sentence.lower())
            if score > best_score:
                best_score = score
                best_sentence = sentence.strip()
        
        return best_sentence if best_sentence else content[:200]

    def answer_question(self, question: str) -> Optional[Query]:
        """Answer a question by searching documents."""
        results = self.search_documents(question)
        
        if not results:
            return Query(question=question, answer="No relevant documents found.")
        
        doc_id, _ = results[0]
        conn = self.db.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT content FROM documents WHERE id = ?', (doc_id,))
        row = cursor.fetchone()
        
        if not row:
            return Query(question=question, answer="Document not found.")
        
        content = row[0]
        answer = self.extract_answer(content, question)
        
        cursor.execute('''
            INSERT INTO queries (question, answer, document_id)
            VALUES (?, ?, ?)
        ''', (question, answer, doc_id))
        
        cursor.execute('''
            INSERT INTO query_history (question, answer)
            VALUES (?, ?)
        ''', (question, answer))
        
        conn.commit()
        
        return Query(question=question, answer=answer, document_id=doc_id)

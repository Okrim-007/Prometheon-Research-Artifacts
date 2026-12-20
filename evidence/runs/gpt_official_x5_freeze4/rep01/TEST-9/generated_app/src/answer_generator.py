import sqlite3
from datetime import datetime
from src.models import Answer
from src.persistence import Database

class AnswerGenerator:
    def __init__(self, db: Database):
        self.db = db

    def generate_answer(self, question_text: str) -> Answer:
        # Simple keyword matching: find documents with terms matching question words
        terms = self._tokenize(question_text)
        if not terms:
            return Answer(text='No valid terms found in question.', confidence=0.0, timestamp=datetime.utcnow())

        doc_scores = {}
        with self.db.cursor() as c:
            for term in terms:
                c.execute('''
                    SELECT d.id, d.content, i.frequency
                    FROM indexes i
                    JOIN documents d ON i.document_id = d.id
                    WHERE i.term = ?
                ''', (term,))
                rows = c.fetchall()
                for row in rows:
                    doc_id = row['id']
                    freq = row['frequency']
                    doc_scores[doc_id] = doc_scores.get(doc_id, 0) + freq

            if not doc_scores:
                return Answer(text='No relevant documents found.', confidence=0.0, timestamp=datetime.utcnow())

            # Pick best scoring document
            best_doc_id = max(doc_scores, key=doc_scores.get)
            best_score = doc_scores[best_doc_id]

            c.execute('SELECT content FROM documents WHERE id = ?', (best_doc_id,))
            row = c.fetchone()
            content = row['content'] if row else ''

        # For simplicity, answer is first 500 chars of best document
        answer_text = content[:500] if content else 'No content available.'
        confidence = min(1.0, best_score / 10.0)  # arbitrary scaling

        return Answer(text=answer_text, confidence=confidence, timestamp=datetime.utcnow())

    def _tokenize(self, text: str) -> list[str]:
        import re
        tokens = re.findall(r'\b\w+\b', text.lower())
        return tokens

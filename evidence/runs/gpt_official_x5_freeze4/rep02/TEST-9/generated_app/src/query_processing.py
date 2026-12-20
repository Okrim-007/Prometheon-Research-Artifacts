import sqlite3
from typing import List
from src.models import Query, Answer
from src.persistence import DatabaseManager


def process_query(query: Query, db_path: str) -> List[Answer]:
    tokens = query.text.lower().split()
    if not tokens:
        return []

    with DatabaseManager(db_path) as db:
        # For simplicity, find documents containing all tokens
        doc_positions = {}
        for token in tokens:
            results = db.search_index(token)
            for doc_id, pos in results:
                if doc_id not in doc_positions:
                    doc_positions[doc_id] = []
                doc_positions[doc_id].append(pos)

        # Filter documents that contain all tokens
        filtered_docs = [doc_id for doc_id, positions in doc_positions.items() if len(positions) >= len(tokens)]

        answers = []
        for doc_id in filtered_docs:
            doc = db.get_document_by_id(doc_id)
            if not doc:
                continue
            # Find snippet: first occurrence of first token
            first_token = tokens[0]
            tokens_in_doc = doc.content.lower().split()
            try:
                idx = tokens_in_doc.index(first_token)
            except ValueError:
                idx = 0
            start = max(0, idx - 5)
            end = min(len(tokens_in_doc), idx + 15)
            snippet = ' '.join(tokens_in_doc[start:end])
            confidence = len(tokens) / (len(tokens_in_doc) if tokens_in_doc else 1)
            answers.append(Answer(document_id=doc_id, snippet=snippet, confidence=confidence))

        # Sort answers by confidence descending
        answers.sort(key=lambda a: a.confidence, reverse=True)
        return answers

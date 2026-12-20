from typing import List
from datetime import datetime
from src.models import Query, Answer
from src.document_manager import DocumentManager

class QueryProcessor:
    def __init__(self, document_manager: DocumentManager):
        self.document_manager = document_manager

    def _validate_query(self, query: Query) -> bool:
        return bool(query.text.strip())

    def process_query(self, query: Query) -> Answer:
        if not self._validate_query(query):
            return Answer(query=query, results=[], generated_at=datetime.utcnow())

        # Use FTS5 syntax for simple full-text search
        search_results_ids = self.document_manager.indexer.search(query.text)

        results: List[str] = []
        for doc_id in search_results_ids:
            doc = self.document_manager.get_document_by_id(doc_id)
            if doc:
                # Extract snippet containing the query text
                snippet = self._extract_snippet(doc.content, query.text)
                results.append(f'[{doc.path}] {snippet}')

        return Answer(query=query, results=results, generated_at=datetime.utcnow())

    def _extract_snippet(self, content: str, query_text: str, snippet_length: int = 150) -> str:
        lower_content = content.lower()
        lower_query = query_text.lower()
        idx = lower_content.find(lower_query)
        if idx == -1:
            # Return start snippet if no exact match
            return content[:snippet_length].replace('\n', ' ') + ('...' if len(content) > snippet_length else '')
        start = max(0, idx - snippet_length // 2)
        end = min(len(content), idx + len(query_text) + snippet_length // 2)
        snippet = content[start:end].replace('\n', ' ')
        if start > 0:
            snippet = '...' + snippet
        if end < len(content):
            snippet = snippet + '...'
        return snippet

from dataclasses import dataclass
from typing import List
from src.index import Index

@dataclass
class Query:
    question: str

class QueryProcessor:
    def __init__(self, indexes: List[Index]):
        self.indexes = indexes

    def process(self, query: Query) -> str:
        # Simple keyword search over tokens
        keywords = query.question.lower().split()
        results = []
        for index in self.indexes:
            tokens_lower = [t.lower() for t in index.tokens]
            if any(k in tokens_lower for k in keywords):
                results.append(f"Document: {index.document_path}")
        if not results:
            return "No documents matched your query."
        return "Matched documents:\n" + "\n".join(results)

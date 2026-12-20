from typing import List
from src.indexing import search_index
from src.persistence import QueryStore, IndexStore

class QueryProcessor:
    def __init__(self, index_store: IndexStore, query_store: QueryStore, index_name: str):
        self.index_store = index_store
        self.query_store = query_store
        self.index_name = index_name

    def answer_question(self, question: str) -> str:
        results = search_index(self.index_store, self.index_name, question)
        if not results:
            answer = "No documents found matching the query."
        else:
            answer = f"Documents matching query: {', '.join(results)}"
        self.query_store.log_query(question, answer)
        return answer


def answer_question(query_processor: QueryProcessor, question: str) -> str:
    return query_processor.answer_question(question)

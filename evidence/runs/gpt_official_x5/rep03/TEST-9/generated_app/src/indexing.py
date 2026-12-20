from typing import Dict, List, Optional
from src.document_processing import parse_document
from src.persistence import DocumentStore, IndexStore

class Indexer:
    def __init__(self, document_store: DocumentStore, index_store: IndexStore):
        self.document_store = document_store
        self.index_store = index_store

    def build_index(self, index_name: str) -> None:
        index = {}
        for filename in self.document_store.list_documents():
            content = self.document_store.load_document(filename)
            if content is None:
                continue
            parsed = parse_document(content)
            words = parsed['content'].lower().split()
            for word in words:
                if word not in index:
                    index[word] = []
                if filename not in index[word]:
                    index[word].append(filename)
        self.index_store.save_index(index_name, index)

    def search_index(self, index_name: str, query: str) -> List[str]:
        index = self.index_store.load_index(index_name)
        if index is None:
            return []
        query_words = query.lower().split()
        result_sets = []
        for word in query_words:
            result_sets.append(set(index.get(word, [])))
        if not result_sets:
            return []
        # Intersection of all sets
        result = set.intersection(*result_sets)
        return sorted(result)


def build_index(document_store: DocumentStore, index_store: IndexStore, index_name: str) -> None:
    indexer = Indexer(document_store, index_store)
    indexer.build_index(index_name)


def search_index(index_store: IndexStore, index_name: str, query: str) -> List[str]:
    indexer = Indexer(None, index_store)  # document_store not needed for search
    return indexer.search_index(index_name, query)

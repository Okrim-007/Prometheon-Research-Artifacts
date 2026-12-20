from persistence import get_documents, save_index
from text_processing import process_text_for_indexing

def create_indexes() -> int:
    """Process ingested documents to create searchable indexes and store them in the persistence layer."""
    documents = get_documents()
    count = 0
    for doc in documents:
        doc_id = doc['id']
        content = doc['content']
        index_data = process_text_for_indexing(content)
        save_index(doc_id, index_data)
        count += 1
    return count

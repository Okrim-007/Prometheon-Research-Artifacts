import persistence
import indexing


def process_query(query_text: str) -> int:
    """Store the query and return its id."""
    return persistence.store_query(query_text)


def retrieve_relevant_documents(query_text: str) -> list:
    """Retrieve documents relevant to the query based on indexed terms."""
    terms = query_text.lower().split()
    doc_id_sets = [set(indexing.query_index(term)) for term in terms if term.strip()]
    if not doc_id_sets:
        return []
    # Intersection of sets to find documents containing all terms
    relevant_doc_ids = set.intersection(*doc_id_sets)
    docs = persistence.fetch_documents()
    doc_map = {doc['id']: doc for doc in docs}
    return [doc_map[doc_id] for doc_id in relevant_doc_ids if doc_id in doc_map]


def generate_answer(query_text: str) -> str:
    """Generate a simple answer by listing relevant document filenames."""
    relevant_docs = retrieve_relevant_documents(query_text)
    if not relevant_docs:
        return "No relevant documents found."
    filenames = [doc['filename'] for doc in relevant_docs]
    return f"Relevant documents: {', '.join(filenames)}"

from src.query_processing import process_query
from src.document_ingestion import ingest_documents
from src.indexing import create_index, store_index
from src.persistence import log_query_response


def run_cli() -> None:
    """Run a simple command-line interface for user queries."""
    print("Loading and indexing documents...")
    create_index()
    documents = ingest_documents()
    for doc_id, content, _metadata in documents:
        store_index(doc_id, content)
    print(f"Indexed {len(documents)} documents.")

    print("Enter your query (empty line to quit):")
    while True:
        query = input('> ').strip()
        if not query:
            print("Exiting.")
            break
        answer = process_query(query)
        print(answer)
        log_query_response(query, answer)

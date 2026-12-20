from pathlib import Path
from src.document import Document
from src.index import IndexManager
from src.query import QueryProcessor
from src.ui import run_ui
from src.persistence import PersistenceManager


def main() -> None:
    base_dir = Path("data")
    persistence = PersistenceManager(base_dir)

    # Load existing documents
    documents = persistence.load_documents()

    # If no documents, prompt user to add one
    if not documents:
        print("No documents found in data/documents. Please add text files there and restart.")
        return

    # Create or load indexes
    index_manager = IndexManager(persistence.indexes_dir)
    indexes = []
    for doc in documents:
        index = index_manager.load_index(str(doc.path))
        if index is None:
            index = index_manager.create_index(doc)
            index_manager.save_index(index)
        indexes.append(index)

    # Initialize query processor
    query_processor = QueryProcessor(indexes)

    # Run UI
    run_ui(query_processor)

if __name__ == "__main__":
    main()

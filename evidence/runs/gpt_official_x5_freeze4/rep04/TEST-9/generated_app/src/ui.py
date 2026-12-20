import sys
from src.persistence import PersistenceLayer
from src.document_manager import DocumentManager
from src.indexer import Indexer
from src.query_processor import QueryProcessor


def run_ui():
    persistence = PersistenceLayer()
    document_manager = DocumentManager(persistence)
    indexer = Indexer(persistence, document_manager)
    query_processor = QueryProcessor(persistence, indexer)

    print("Welcome to the Document Query System.")
    print("Commands:")
    print("  add <filename> - Add or update a document from the documents directory")
    print("  index <filename> - Index a specific document")
    print("  index_all - Index all documents")
    print("  query <text> - Query the indexed documents")
    print("  exit - Exit the program")

    while True:
        try:
            inp = input("Enter command: ").strip()
        except EOFError:
            print()
            break
        if not inp:
            continue
        parts = inp.split(maxsplit=1)
        cmd = parts[0].lower()
        arg = parts[1] if len(parts) > 1 else None

        if cmd == "exit":
            break

        elif cmd == "add":
            if not arg:
                print("Usage: add <filename>")
                continue
            content = document_manager.load_document(arg)
            if content is None:
                print(f"Document '{arg}' not found in documents directory.")
                continue
            doc_id = document_manager.save_document(arg, content)
            print(f"Document '{arg}' saved with id {doc_id}.")

        elif cmd == "index":
            if not arg:
                print("Usage: index <filename>")
                continue
            try:
                indexer.index_document(arg)
                print(f"Document '{arg}' indexed.")
            except FileNotFoundError as e:
                print(str(e))

        elif cmd == "index_all":
            indexer.index_all_documents()
            print("All documents indexed.")

        elif cmd == "query":
            if not arg:
                print("Usage: query <text>")
                continue
            results = query_processor.process_query(arg)
            if not results:
                print("No results found.")
            else:
                print(f"Top {len(results)} results:")
                for i, (snippet, score) in enumerate(results, 1):
                    print(f"{i}. (score: {score:.4f}) {snippet}")

        else:
            print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    run_ui()

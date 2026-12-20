import sys
from src.configuration import load_config
from src.persistence import DocumentStore, IndexStore, QueryStore
from src.document_processing import DocumentLoader
from src.indexing import build_index
from src.querying import QueryProcessor


def main() -> None:
    config = load_config()

    document_store = DocumentStore(config.document_dir)
    index_store = IndexStore(config.index_dir)
    query_store = QueryStore(config.query_log_path)

    document_loader = DocumentLoader(document_store)

    index_name = 'default'

    # Build index at startup
    build_index(document_store, index_store, index_name)

    query_processor = QueryProcessor(index_store, query_store, index_name)

    print("Welcome to the Document Query CLI.")
    print("Type your query or 'exit' to quit.")

    while True:
        try:
            query = input('> ').strip()
        except EOFError:
            print()
            break
        if query.lower() in ('exit', 'quit'):
            break
        if not query:
            continue
        answer = query_processor.answer_question(query)
        print(answer)

if __name__ == '__main__':
    main()

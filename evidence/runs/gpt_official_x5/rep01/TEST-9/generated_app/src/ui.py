import query_processing
import ingestion
import os


def run_cli():
    print("Welcome to the Document Query CLI.")
    print("Commands:")
    print("  ingest <directory>  - Ingest all .txt documents from directory")
    print("  query <text>       - Query the indexed documents")
    print("  exit               - Exit the CLI")

    while True:
        try:
            inp = input('> ').strip()
        except EOFError:
            print()
            break
        if not inp:
            continue
        if inp.lower() == 'exit':
            break
        if inp.startswith('ingest '):
            dir_path = inp[7:].strip()
            if not os.path.isdir(dir_path):
                print(f"Directory not found: {dir_path}")
                continue
            ingested = ingestion.ingest_documents(dir_path)
            print(f"Ingested {len(ingested)} documents from {dir_path}.")
            # After ingestion, create indexes
            for doc_meta in ingested:
                doc_id = None
                docs = query_processing.persistence.fetch_documents()
                for d in docs:
                    if d['filename'] == doc_meta['filename']:
                        doc_id = d['id']
                        break
                if doc_id is not None:
                    with open(doc_meta['path'], 'r', encoding='utf-8') as f:
                        content = f.read()
                    query_processing.indexing.create_index(doc_id, content)
            continue
        if inp.startswith('query '):
            query_text = inp[6:].strip()
            if not query_text:
                print("Please enter a non-empty query.")
                continue
            query_processing.process_query(query_text)
            answer = query_processing.generate_answer(query_text)
            print(answer)
            continue
        print("Unknown command. Use 'ingest <directory>', 'query <text>', or 'exit'.")

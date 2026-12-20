from src.document_store import ingest_document, list_documents, delete_document, get_document_by_id
from src.query_engine import retrieve_top_k_chunks, construct_context, generate_answer
from src.query_history import store_query_result, get_query_history, get_query_by_id
from src.database import get_connection, close_connection

def display_menu():
    print("\n=== Document Query System ===")
    print("1. Ingest Document")
    print("2. List Documents")
    print("3. Query Documents")
    print("4. View Query History")
    print("5. Delete Document")
    print("6. Exit")
    print("=============================")

def get_user_input(prompt):
    return input(prompt).strip()

def run_cli():
    while True:
        display_menu()
        choice = get_user_input("Select option (1-6): ")
        
        if choice == '1':
            title = get_user_input("Enter document title: ")
            print("Enter document content (type 'END' on a new line when done):")
            lines = []
            while True:
                line = input()
                if line.strip() == 'END':
                    break
                lines.append(line)
            content = '\n'.join(lines)
            
            doc_id = ingest_document(title, content)
            if doc_id:
                print(f"Document ingested successfully (ID: {doc_id})")
            else:
                print("Document already exists (duplicate content).")
        
        elif choice == '2':
            docs = list_documents()
            if docs:
                print("\nDocuments:")
                for doc_id, title, created_at in docs:
                    print(f"  [{doc_id}] {title} ({created_at})")
            else:
                print("No documents found.")
        
        elif choice == '3':
            query = get_user_input("Enter your query: ")
            top_chunks = retrieve_top_k_chunks(query, k=3)
            context = construct_context(top_chunks)
            answer = generate_answer(query, context)
            
            source_ids = []
            if top_chunks:
                conn = get_connection()
                cursor = conn.cursor()
                for item in top_chunks:
                    if item['chunk_id']:
                        cursor.execute('SELECT document_id FROM chunks WHERE id = ?', (item['chunk_id'],))
                        result = cursor.fetchone()
                        if result:
                            source_ids.append(result[0])
                close_connection(conn)
            
            store_query_result(query, answer, list(set(source_ids)))
            print(f"\nAnswer: {answer}")
        
        elif choice == '4':
            history = get_query_history()
            if history:
                print("\nQuery History:")
                for qid, query_text, created_at in history:
                    print(f"  [{qid}] {query_text[:50]}... ({created_at})")
                    view = get_user_input("View details? (y/n): ")
                    if view.lower() == 'y':
                        result, sources = get_query_by_id(qid)
                        if result:
                            print(f"    Query: {result[1]}")
                            print(f"    Answer: {result[2][:100]}...")
                            print(f"    Sources: {sources}")
            else:
                print("No query history.")
        
        elif choice == '5':
            docs = list_documents()
            if docs:
                doc_id = get_user_input("Enter document ID to delete: ")
                try:
                    delete_document(int(doc_id))
                    print("Document deleted.")
                except ValueError:
                    print("Invalid ID.")
            else:
                print("No documents to delete.")
        
        elif choice == '6':
            print("Exiting...")
            break
        
        else:
            print("Invalid option.")

from src.indexer import Indexer
from src.query_engine import QueryEngine
from src.database import Database

def prompt_user(prompt_text):
    return input(prompt_text).strip()

def run_interactive_session():
    db = Database()
    indexer = Indexer(db)
    query_engine = QueryEngine(db)
    
    print("\n=== Prometheon Local Search Engine ===")
    print("Commands: 'index <path>', 'query <text>', 'status', 'exit'\n")
    
    while True:
        user_input = prompt_user("> ").strip()
        
        if not user_input:
            continue
        
        if user_input.lower() == 'exit':
            print("Goodbye!")
            break
        
        if user_input.lower() == 'status':
            status = indexer.get_index_status()
            print(f"Indexed documents: {status['documents']}, Chunks: {status['chunks']}")
            continue
        
        if user_input.lower().startswith('index '):
            folder_path = user_input[6:].strip()
            print(f"Indexing {folder_path}...")
            count = indexer.index_folder(folder_path)
            print(f"Indexed {count} files.")
            continue
        
        if user_input.lower().startswith('query '):
            query = user_input[6:].strip()
            print("\nSearching...")
            answer = query_engine.answer_question(query)
            print(f"\n{answer}\n")
            continue
        
        print("Unknown command. Use 'index <path>', 'query <text>', 'status', or 'exit'.")
    
    db.close()

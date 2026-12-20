"""CLI entrypoint for RAG application."""
import sys
import pathlib
from src.database import Database, init_database
from src.embeddings import EmbeddingModel
from src.indexer import Indexer
from src.query_engine import QueryEngine
from src.config import DB_PATH


def print_usage():
    """Print usage information."""
    print("Usage:")
    print("  python -m src.main init                    - Initialize database")
    print("  python -m src.main index <folder_path>     - Index documents in folder")
    print("  python -m src.main query <question>        - Query indexed documents")
    print("  python -m src.main help                    - Show this help message")


def cmd_init():
    """Initialize the database."""
    print(f"Initializing database at {DB_PATH}...")
    init_database(DB_PATH)
    print("Database initialized successfully.")


def cmd_index(folder_path_str: str):
    """Index documents in the specified folder."""
    folder_path = pathlib.Path(folder_path_str)
    
    if not folder_path.exists():
        print(f"Error: Folder does not exist: {folder_path}")
        return
    
    if not DB_PATH.exists():
        print("Database not initialized. Run 'init' command first.")
        return
    
    print(f"Loading embedding model...")
    embedding_model = EmbeddingModel()
    
    print(f"Indexing folder: {folder_path}")
    db = Database(DB_PATH)
    db.connect()
    
    indexer = Indexer(db, embedding_model)
    indexer.index_folder(folder_path)
    
    db.close()
    print("Indexing complete.")


def cmd_query(question: str):
    """Query the indexed documents."""
    if not DB_PATH.exists():
        print("Database not initialized. Run 'init' command first.")
        return
    
    print(f"Loading embedding model...")
    embedding_model = EmbeddingModel()
    
    db = Database(DB_PATH)
    db.connect()
    
    query_engine = QueryEngine(db, embedding_model)
    
    print(f"\nQuestion: {question}\n")
    answer = query_engine.answer_question(question)
    print(answer)
    
    db.close()


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print_usage()
        return
    
    command = sys.argv[1].lower()
    
    if command == "init":
        cmd_init()
    elif command == "index":
        if len(sys.argv) < 3:
            print("Error: Missing folder path argument")
            print_usage()
            return
        cmd_index(sys.argv[2])
    elif command == "query":
        if len(sys.argv) < 3:
            print("Error: Missing question argument")
            print_usage()
            return
        question = " ".join(sys.argv[2:])
        cmd_query(question)
    elif command == "help":
        print_usage()
    else:
        print(f"Unknown command: {command}")
        print_usage()


if __name__ == "__main__":
    main()

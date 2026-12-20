import sys
from src.indexer import index_folder
from src.query import answer_question
from src.config import DB_PATH

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python -m src.main index <folder_path>")
        print("  python -m src.main query <question>")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "index":
        if len(sys.argv) < 3:
            print("Error: Please provide a folder path to index.")
            print("Usage: python -m src.main index <folder_path>")
            sys.exit(1)
        
        folder_path = sys.argv[2]
        print(f"Indexing folder: {folder_path}")
        print(f"Database: {DB_PATH}\n")
        index_folder(folder_path)
    
    elif command == "query":
        if len(sys.argv) < 3:
            print("Error: Please provide a question to query.")
            print("Usage: python -m src.main query <question>")
            sys.exit(1)
        
        question = " ".join(sys.argv[2:])
        answer_question(question)
    
    else:
        print(f"Error: Unknown command '{command}'")
        print("Valid commands: index, query")
        sys.exit(1)

if __name__ == "__main__":
    main()

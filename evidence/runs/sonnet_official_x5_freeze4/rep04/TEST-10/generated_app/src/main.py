import sys
import os
from src.database import init_database
from src.embeddings import EmbeddingModel
from src.indexer import index_folder
from src.query_engine import answer_question

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src.main <command> [args]")
        print("Commands:")
        print("  index <folder_path>  - Index all .txt files in folder")
        print("  query <question>     - Query the indexed documents")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    # Initialize database
    db_path = "knowledge_base.db"
    init_database(db_path)
    
    # Initialize embedding model (shared across operations)
    print("Loading embedding model...")
    embedding_model = EmbeddingModel()
    
    if command == "index":
        if len(sys.argv) < 3:
            print("Error: Please provide folder path")
            sys.exit(1)
        folder_path = sys.argv[2]
        if not os.path.exists(folder_path):
            print(f"Error: Folder '{folder_path}' does not exist")
            sys.exit(1)
        print(f"Indexing folder: {folder_path}")
        index_folder(folder_path, db_path, embedding_model)
        print("Indexing complete")
    
    elif command == "query":
        if len(sys.argv) < 3:
            print("Error: Please provide a question")
            sys.exit(1)
        question = " ".join(sys.argv[2:])
        print(f"Question: {question}")
        results = answer_question(question, db_path, embedding_model)
        print("\nTop results:")
        for i, result in enumerate(results, 1):
            print(f"\n{i}. [Score: {result['score']:.4f}] {result['document']}")
            print(f"   {result['text'][:200]}...")
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()

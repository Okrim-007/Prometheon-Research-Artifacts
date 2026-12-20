import os
import sys
from src.database import Database
from src.indexer import index_folder
from src.query_engine import answer_question
from src.config import DB_PATH

def main():
    """Main interactive session orchestrator."""
    db = Database(DB_PATH)
    
    print("=" * 60)
    print("Prometheon Local Document Search Engine")
    print("=" * 60)
    
    while True:
        print("\nOptions:")
        print("1. Index a folder")
        print("2. Search documents")
        print("3. Show statistics")
        print("4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == '1':
            folder_path = input("Enter folder path to index: ").strip()
            if os.path.isdir(folder_path):
                print("Indexing...")
                chunk_count = index_folder(folder_path, db)
                print(f"Successfully indexed {chunk_count} chunks.")
            else:
                print("Invalid folder path.")
        
        elif choice == '2':
            query = input("Enter search query: ").strip()
            if query:
                print("\nSearching...")
                answer = answer_question(db, query)
                print("\n" + answer)
        
        elif choice == '3':
            doc_count = db.get_document_count()
            chunk_count = db.get_chunk_count()
            print(f"\nDocuments indexed: {doc_count}")
            print(f"Total chunks: {chunk_count}")
        
        elif choice == '4':
            print("Exiting...")
            db.close()
            break
        
        else:
            print("Invalid option.")

if __name__ == '__main__':
    main()

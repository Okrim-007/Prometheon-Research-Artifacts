import os
import sys
from src.database import Database
from src.indexer import index_folder
from src.query_engine import answer_question

def print_menu():
    """Display main menu."""
    print("\n=== Prometheon Document Search ===")
    print("1. Index a folder")
    print("2. Search documents")
    print("3. Exit")
    print("===================================")

def display_results(response: dict):
    """Display search results."""
    print(f"\nQuery: {response['question']}")
    print(f"Found {response['result_count']} results:\n")
    
    for i, result in enumerate(response['results'], 1):
        print(f"Result {i} (Score: {result['similarity_score']})")
        print(f"Document: {result['document_id']}")
        print(f"Text: {result['chunk_text'][:200]}...")
        print()

def main():
    """Main application loop."""
    print("Prometheon - Local Document Search Engine")
    print("Using deterministic embeddings and SQLite3")
    
    db = Database()
    
    while True:
        print_menu()
        choice = input("Select option (1-3): ").strip()
        
        if choice == '1':
            folder_path = input("Enter folder path to index: ").strip()
            if os.path.isdir(folder_path):
                index_name = input("Enter index name (default: 'default'): ").strip() or 'default'
                index_folder(folder_path, index_name)
            else:
                print(f"Error: Folder not found: {folder_path}")
        
        elif choice == '2':
            query = input("Enter search query: ").strip()
            if query:
                response = answer_question(query, db)
                display_results(response)
            else:
                print("Query cannot be empty.")
        
        elif choice == '3':
            print("Exiting Prometheon.")
            db.close()
            break
        
        else:
            print("Invalid option. Please select 1, 2, or 3.")

if __name__ == '__main__':
    main()

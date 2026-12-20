"""CLI entrypoint for document indexing and querying."""

import sys
from pathlib import Path
from src.indexer import index_folder
from src.query import answer_question
from src.config import TOP_K_RESULTS


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python -m src.main index <folder_path>")
        print("  python -m src.main query <question>")
        sys.exit(1)
    
    command = sys.argv[1].lower()
    
    if command == "index":
        if len(sys.argv) < 3:
            print("Error: Please provide a folder path to index")
            print("Usage: python -m src.main index <folder_path>")
            sys.exit(1)
        
        folder_path = sys.argv[2]
        try:
            index_folder(folder_path)
        except Exception as e:
            print(f"Error during indexing: {e}")
            sys.exit(1)
    
    elif command == "query":
        if len(sys.argv) < 3:
            print("Error: Please provide a question")
            print("Usage: python -m src.main query <question>")
            sys.exit(1)
        
        question = ' '.join(sys.argv[2:])
        
        try:
            results = answer_question(question)
            
            if not results:
                print("No results found.")
                return
            
            print(f"\nTop {len(results)} results for: {question}\n")
            print("=" * 80)
            
            for idx, (content, similarity, filename, filepath) in enumerate(results, 1):
                print(f"\nResult {idx} (similarity: {similarity:.4f})")
                print(f"File: {filename}")
                print(f"Path: {filepath}")
                print(f"\nContent preview:")
                preview = content[:300] + "..." if len(content) > 300 else content
                print(preview)
                print("-" * 80)
        
        except Exception as e:
            print(f"Error during query: {e}")
            sys.exit(1)
    
    else:
        print(f"Unknown command: {command}")
        print("Available commands: index, query")
        sys.exit(1)


if __name__ == "__main__":
    main()

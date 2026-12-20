"""CLI entry point for the RAG application."""

import sys
from src.indexer import index_folder
from src.query import answer_question


def print_usage():
    """Print usage information."""
    print("Usage:")
    print("  python -m src.main index <folder_path>   - Index all text files in a folder")
    print("  python -m src.main query <question>      - Query the indexed documents")
    print("\nExamples:")
    print("  python -m src.main index ./documents")
    print("  python -m src.main query 'What is machine learning?'")


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print_usage()
        return
    
    command = sys.argv[1].lower()
    
    if command == 'index':
        if len(sys.argv) < 3:
            print("Error: Missing folder path")
            print_usage()
            return
        
        folder_path = sys.argv[2]
        print(f"Indexing folder: {folder_path}")
        index_folder(folder_path)
    
    elif command == 'query':
        if len(sys.argv) < 3:
            print("Error: Missing question")
            print_usage()
            return
        
        question = ' '.join(sys.argv[2:])
        print(f"Question: {question}\n")
        
        results = answer_question(question)
        
        if not results:
            print("No results found.")
            return
        
        print(f"Found {len(results)} relevant chunks:\n")
        
        for i, result in enumerate(results, 1):
            print(f"Result {i}:")
            print(f"  Source: {result['file_path']}")
            print(f"  Similarity: {result['similarity']:.4f}")
            print(f"  Content: {result['content'][:200]}..." if len(result['content']) > 200 else f"  Content: {result['content']}")
            print()
    
    else:
        print(f"Error: Unknown command '{command}'")
        print_usage()


if __name__ == '__main__':
    main()

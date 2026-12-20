"""CLI entrypoint for RAG system."""
import sys
from pathlib import Path
from src.database import init_database, Database
from src.indexer import Indexer
from src.query_engine import QueryEngine


def main():
    """Main CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python -m src.main init                    - Initialize database")
        print("  python -m src.main index <folder_path>     - Index documents in folder")
        print("  python -m src.main query <question>        - Query the indexed documents")
        return 1
    
    command = sys.argv[1].lower()
    
    if command == 'init':
        init_database()
        return 0
    
    elif command == 'index':
        if len(sys.argv) < 3:
            print("Error: Please provide a folder path to index")
            return 1
        
        folder_path = Path(sys.argv[2])
        
        with Database() as db:
            indexer = Indexer(db)
            result = indexer.index_folder(folder_path)
            print(f"\nIndexing complete:")
            print(f"  Files indexed: {result['files']}")
            print(f"  Chunks created: {result['chunks']}")
        
        return 0
    
    elif command == 'query':
        if len(sys.argv) < 3:
            print("Error: Please provide a question to query")
            return 1
        
        question = ' '.join(sys.argv[2:])
        
        with Database() as db:
            engine = QueryEngine(db)
            result = engine.answer_question(question)
            
            print(f"\nQuestion: {result['question']}")
            print(f"\nAnswer:\n{result['answer']}")
            print(f"\nSources ({len(result['sources'])} chunks):")
            for i, source in enumerate(result['sources'], 1):
                print(f"\n  [{i}] {source['file']} (chunk {source['chunk_index']}, similarity: {source['similarity']})")
                print(f"      {source['text']}")
        
        return 0
    
    else:
        print(f"Error: Unknown command '{command}'")
        print("Valid commands: init, index, query")
        return 1


if __name__ == '__main__':
    sys.exit(main())

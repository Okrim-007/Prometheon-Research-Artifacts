"""Command handlers for CLI operations."""
import sys
from pathlib import Path

from src.indexer import DocumentIndexer
from src.search import SearchEngine
from src.config import Config


class IndexCommand:
    """Handle index command."""
    
    def __init__(self, config: Config):
        self.indexer = DocumentIndexer(config)
    
    def execute(self, path: str, recursive: bool = False):
        """Index a file or directory."""
        path_obj = Path(path)
        
        if path_obj.is_file():
            self.indexer.index_file(path)
        elif path_obj.is_dir():
            docs = self.indexer.index_directory(path, recursive)
            print(f"\nIndexed {len(docs)} documents")
        else:
            print(f"Error: Invalid path: {path}")
            sys.exit(1)


class QueryCommand:
    """Handle query command."""
    
    def __init__(self, config: Config):
        self.search_engine = SearchEngine(config)
    
    def execute(self, query: str, max_results: int = None):
        """Execute a search query."""
        results = self.search_engine.search(query, max_results)
        
        if not results:
            print("No results found")
            return
        
        print(f"\nFound {len(results)} results:\n")
        
        for i, result in enumerate(results, 1):
            print(f"Result {i} (score: {result.score:.4f})")
            print(f"Document: {result.document_path}")
            print(f"Chunk: {result.chunk_index}")
            print(f"Content: {result.content[:200]}..." if len(result.content) > 200 else f"Content: {result.content}")
            print("-" * 80)


class ListCommand:
    """Handle list command."""
    
    def __init__(self, config: Config):
        self.search_engine = SearchEngine(config)
    
    def execute(self):
        """List all indexed documents."""
        documents = self.search_engine.list_documents()
        
        if not documents:
            print("No documents indexed")
            return
        
        print(f"\nIndexed documents ({len(documents)}):")
        print("-" * 80)
        
        for doc in documents:
            print(f"ID: {doc['id']}")
            print(f"Path: {doc['path']}")
            print(f"Indexed: {doc['indexed_at']}")
            print(f"Chunks: {doc['chunk_count']}")
            print("-" * 80)


class RemoveCommand:
    """Handle remove command."""
    
    def __init__(self, config: Config):
        self.indexer = DocumentIndexer(config)
    
    def execute(self, doc_id: int):
        """Remove a document from the index."""
        if self.indexer.remove_document(doc_id):
            print(f"Removed document {doc_id}")
        else:
            print(f"Error removing document {doc_id}")


class RebuildCommand:
    """Handle rebuild command."""
    
    def __init__(self, config: Config):
        self.indexer = DocumentIndexer(config)
    
    def execute(self):
        """Rebuild the entire index."""
        print("Rebuilding index...")
        count = self.indexer.rebuild_index()
        print(f"Rebuilt index with {count} documents")


class StatsCommand:
    """Handle stats command."""
    
    def __init__(self, config: Config):
        self.search_engine = SearchEngine(config)
    
    def execute(self):
        """Display index statistics."""
        stats = self.search_engine.get_document_stats()
        
        print("\nIndex Statistics:")
        print("-" * 40)
        print(f"Documents: {stats['document_count']}")
        print(f"Chunks: {stats['chunk_count']}")
        print(f"Avg chunks per document: {stats['avg_chunks_per_doc']}")

from typing import List
from src.indexer import DocumentIndexer
from src.search import SearchEngine
from src.index_manager import IndexManager
from src.database import init_database
from src.config import Config


class CommandHandler:
    """Handles CLI command execution."""
    
    def __init__(self):
        self.config = Config()
        init_database(self.config)
        self.indexer = DocumentIndexer(self.config)
        self.search_engine = SearchEngine(self.config)
        self.index_manager = IndexManager(self.config)
    
    def index_file(self, file_path: str) -> str:
        """Index a single file."""
        if self.indexer.index_file(file_path):
            return f"Successfully indexed: {file_path}"
        else:
            return f"Failed to index: {file_path}"
    
    def index_directory(self, directory_path: str, recursive: bool = True) -> str:
        """Index a directory."""
        stats = self.indexer.index_directory(directory_path, recursive)
        return f"Indexed {stats['success']} files, {stats['failed']} failed"
    
    def search(self, query: str) -> str:
        """Search for documents."""
        results = self.search_engine.search(query)
        
        if not results:
            return "No results found."
        
        output = [f"Found {len(results)} results:\n"]
        
        for i, result in enumerate(results, 1):
            output.append(f"\n{i}. {result.file_path}")
            output.append(f"   Score: {result.relevance_score:.2f}")
            output.append(f"   Chunk {result.chunk_index}:")
            preview = result.chunk_content[:200]
            if len(result.chunk_content) > 200:
                preview += "..."
            output.append(f"   {preview}")
        
        return '\n'.join(output)
    
    def list_documents(self) -> str:
        """List all indexed documents."""
        documents = self.index_manager.list_documents()
        
        if not documents:
            return "No documents indexed."
        
        output = [f"Total documents: {len(documents)}\n"]
        
        for doc in documents:
            output.append(f"\n{doc['file_path']}")
            output.append(f"  Indexed: {doc['indexed_at']}")
            output.append(f"  Size: {doc['file_size']} bytes")
            output.append(f"  Chunks: {doc['chunk_count']}")
        
        return '\n'.join(output)
    
    def remove_document(self, file_path: str) -> str:
        """Remove a document from the index."""
        if self.index_manager.remove_document(file_path):
            return f"Removed: {file_path}"
        else:
            return f"Document not found: {file_path}"
    
    def show_statistics(self) -> str:
        """Show index statistics."""
        stats = self.index_manager.get_statistics()
        
        output = [
            "Index Statistics:",
            f"  Documents: {stats['document_count']}",
            f"  Chunks: {stats['chunk_count']}",
            f"  Total size: {stats['total_size_bytes']:,} bytes"
        ]
        
        return '\n'.join(output)
    
    def rebuild_index(self) -> str:
        """Rebuild the entire index."""
        if self.index_manager.rebuild_index():
            return "Index rebuilt successfully."
        else:
            return "Failed to rebuild index."

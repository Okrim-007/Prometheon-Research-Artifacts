import sys
from pathlib import Path
from src.indexer import DocumentIndexer, index_directory, index_file
from src.search import SearchEngine
from src.models import Document, Chunk
from src.database import init_database
from src.display import display_answer, display_stats, display_documents


class IndexCommand:
    """Command to index documents."""
    
    def execute(self, args):
        """Execute index command."""
        if len(args) < 1:
            print("Usage: docqa index <path> [--recursive]")
            return 1
        
        path = args[0]
        recursive = '--recursive' in args or '-r' in args
        
        path_obj = Path(path)
        
        try:
            if path_obj.is_file():
                print(f"Indexing file: {path}")
                doc_id, chunk_count = index_file(path)
                print(f"Indexed document {doc_id} with {chunk_count} chunks.")
            elif path_obj.is_dir():
                print(f"Indexing directory: {path} (recursive={recursive})")
                indexed, errors = index_directory(path, recursive=recursive)
                print(f"\nIndexed {len(indexed)} file(s).")
                
                if errors:
                    print(f"\nErrors ({len(errors)}):")
                    for file_path, error in errors:
                        print(f"  {file_path}: {error}")
            else:
                print(f"Error: Path not found: {path}")
                return 1
        except Exception as e:
            print(f"Error: {e}")
            return 1
        
        return 0


class QueryCommand:
    """Command to query documents."""
    
    def execute(self, args):
        """Execute query command."""
        if len(args) < 1:
            print("Usage: docqa query <query text>")
            return 1
        
        query_text = ' '.join(args)
        
        try:
            engine = SearchEngine()
            results = engine.query(query_text)
            display_answer(results)
        except Exception as e:
            print(f"Error: {e}")
            return 1
        
        return 0


class ListCommand:
    """Command to list indexed documents."""
    
    def execute(self, args):
        """Execute list command."""
        try:
            documents = Document.get_all()
            display_documents(documents)
        except Exception as e:
            print(f"Error: {e}")
            return 1
        
        return 0


class RemoveCommand:
    """Command to remove a document from index."""
    
    def execute(self, args):
        """Execute remove command."""
        if len(args) < 1:
            print("Usage: docqa remove <document_id>")
            return 1
        
        try:
            doc_id = int(args[0])
            Document.delete(doc_id)
            print(f"Removed document {doc_id} from index.")
        except ValueError:
            print("Error: Document ID must be an integer.")
            return 1
        except Exception as e:
            print(f"Error: {e}")
            return 1
        
        return 0


class RebuildCommand:
    """Command to rebuild the entire index."""
    
    def execute(self, args):
        """Execute rebuild command."""
        try:
            # Get all documents
            documents = Document.get_all()
            
            if not documents:
                print("No documents to rebuild.")
                return 0
            
            print(f"Rebuilding index for {len(documents)} document(s)...")
            
            indexer = DocumentIndexer()
            success_count = 0
            error_count = 0
            
            for doc in documents:
                try:
                    path = doc.path
                    if Path(path).exists():
                        doc_id, chunk_count = indexer.index_file(path)
                        print(f"  Reindexed: {path} ({chunk_count} chunks)")
                        success_count += 1
                    else:
                        print(f"  Skipped (not found): {path}")
                        error_count += 1
                except Exception as e:
                    print(f"  Error indexing {doc.path}: {e}")
                    error_count += 1
            
            print(f"\nRebuild complete: {success_count} succeeded, {error_count} failed.")
        except Exception as e:
            print(f"Error: {e}")
            return 1
        
        return 0


class StatsCommand:
    """Command to display database statistics."""
    
    def execute(self, args):
        """Execute stats command."""
        try:
            doc_count = Document.count()
            chunk_count = Chunk.count()
            avg_chunks = chunk_count / doc_count if doc_count > 0 else 0
            
            stats = {
                'documents': doc_count,
                'chunks': chunk_count,
                'avg_chunks': avg_chunks
            }
            
            display_stats(stats)
        except Exception as e:
            print(f"Error: {e}")
            return 1
        
        return 0

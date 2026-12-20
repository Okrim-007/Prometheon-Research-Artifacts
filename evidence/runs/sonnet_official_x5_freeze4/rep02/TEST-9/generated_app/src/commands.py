from src.indexer import DocumentIndexer
from src.search import SearchEngine
from src.database import get_connection
from src.display import ResultFormatter

class IndexCommand:
    def execute(self, directory):
        print(f"Indexing directory: {directory}")
        indexer = DocumentIndexer()
        stats = indexer.index_directory(directory)
        print(f"\nIndexing complete:")
        print(f"  Documents processed: {stats['documents_processed']}")
        print(f"  Documents indexed: {stats['documents_indexed']}")
        print(f"  Chunks created: {stats['chunks_created']}")
        print(f"  Duplicates skipped: {stats['duplicates_skipped']}")

class QueryCommand:
    def execute(self, question):
        print(f"Searching for: {question}\n")
        engine = SearchEngine()
        results = engine.search(question)
        
        if not results:
            print("No relevant results found.")
            return
        
        formatter = ResultFormatter()
        formatter.display_results(results)

class ManageCommand:
    def list_documents(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, file_path, indexed_at, 
                   (SELECT COUNT(*) FROM chunks WHERE document_id = documents.id) as chunk_count
            FROM documents
            ORDER BY indexed_at DESC
        """)
        docs = cursor.fetchall()
        conn.close()
        
        if not docs:
            print("No documents in index.")
            return
        
        print(f"\nIndexed Documents ({len(docs)}):")
        print("-" * 80)
        for doc in docs:
            print(f"ID: {doc[0]}")
            print(f"  Path: {doc[1]}")
            print(f"  Indexed: {doc[2]}")
            print(f"  Chunks: {doc[3]}")
            print()
    
    def remove_document(self, doc_id):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT file_path FROM documents WHERE id = ?", (doc_id,))
        doc = cursor.fetchone()
        
        if not doc:
            print(f"Document ID {doc_id} not found.")
            conn.close()
            return
        
        cursor.execute("DELETE FROM chunks WHERE document_id = ?", (doc_id,))
        cursor.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
        conn.commit()
        conn.close()
        
        print(f"Removed document: {doc[0]}")
    
    def rebuild_index(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT file_path FROM documents")
        paths = [row[0] for row in cursor.fetchall()]
        conn.close()
        
        if not paths:
            print("No documents to rebuild.")
            return
        
        print(f"Rebuilding index for {len(paths)} documents...")
        
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM chunks")
        cursor.execute("DELETE FROM documents")
        cursor.execute("DELETE FROM queries")
        conn.commit()
        conn.close()
        
        indexer = DocumentIndexer()
        for path in paths:
            try:
                indexer.index_file(path)
            except Exception as e:
                print(f"Error reindexing {path}: {e}")
        
        print("Rebuild complete.")
    
    def show_stats(self):
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("SELECT COUNT(*) FROM documents")
        doc_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM chunks")
        chunk_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM queries")
        query_count = cursor.fetchone()[0]
        
        cursor.execute("SELECT SUM(LENGTH(content)) FROM chunks")
        total_chars = cursor.fetchone()[0] or 0
        
        conn.close()
        
        print("\nKnowledge Base Statistics:")
        print("-" * 40)
        print(f"Documents: {doc_count}")
        print(f"Chunks: {chunk_count}")
        print(f"Queries: {query_count}")
        print(f"Total characters indexed: {total_chars:,}")

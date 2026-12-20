from pathlib import Path
from src.database import Database
from src.document_manager import DocumentManager
from src.query_engine import QueryEngine

class CommandLineInterface:
    def __init__(self, db: Database):
        self.db = db
        self.doc_manager = DocumentManager(db)
        self.query_engine = QueryEngine(db)
    
    def display_menu(self):
        print("\n=== Document Q&A System ===")
        print("1. Ingest Document")
        print("2. List Documents")
        print("3. Ask Question")
        print("4. View Query History")
        print("5. Delete Document")
        print("6. Exit")
        print("=========================")
    
    def get_user_input(self, prompt: str) -> str:
        return input(prompt).strip()
    
    def run(self):
        while True:
            self.display_menu()
            choice = self.get_user_input("Select option (1-6): ")
            
            if choice == '1':
                self._ingest_document()
            elif choice == '2':
                self._list_documents()
            elif choice == '3':
                self._ask_question()
            elif choice == '4':
                self._view_history()
            elif choice == '5':
                self._delete_document()
            elif choice == '6':
                print("Exiting...")
                break
            else:
                print("Invalid option. Please try again.")
    
    def _ingest_document(self):
        file_path = self.get_user_input("Enter file path: ")
        try:
            path = Path(file_path)
            doc_id = self.doc_manager.ingest_document(path)
            print(f"Document ingested successfully. ID: {doc_id}")
        except Exception as e:
            print(f"Error: {e}")
    
    def _list_documents(self):
        docs = self.doc_manager.list_documents()
        if not docs:
            print("No documents found.")
            return
        
        print("\nDocuments:")
        for doc in docs:
            print(f"  ID: {doc.id}, Title: {doc.title}, Created: {doc.created_at}")
    
    def _ask_question(self):
        question = self.get_user_input("Enter your question: ")
        doc_id_str = self.get_user_input("Document ID (leave blank for all): ")
        
        doc_id = None
        if doc_id_str:
            try:
                doc_id = int(doc_id_str)
            except ValueError:
                print("Invalid document ID.")
                return
        
        answer, used_doc_id = self.query_engine.answer_question(question, doc_id)
        
        if answer:
            print(f"\nAnswer: {answer}")
            print(f"From Document ID: {used_doc_id}")
        else:
            print("No answer found.")
    
    def _view_history(self):
        history = self.query_engine.get_query_history()
        if not history:
            print("No query history.")
            return
        
        print("\nQuery History:")
        for item in history:
            print(f"  Q: {item.question}")
            print(f"  A: {item.answer}")
            print(f"  Doc ID: {item.document_id}, Time: {item.timestamp}")
            print()
    
    def _delete_document(self):
        doc_id_str = self.get_user_input("Enter document ID to delete: ")
        try:
            doc_id = int(doc_id_str)
            if self.doc_manager.delete_document(doc_id):
                print("Document deleted successfully.")
            else:
                print("Document not found.")
        except ValueError:
            print("Invalid document ID.")

def display_menu():
    cli = CommandLineInterface(Database())
    cli.display_menu()

def get_user_input(prompt: str) -> str:
    return input(prompt).strip()

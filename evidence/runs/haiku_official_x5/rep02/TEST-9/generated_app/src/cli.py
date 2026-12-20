from src.document_manager import DocumentManager
from src.query_engine import QueryEngine
from src.database import Database

class CommandLineInterface:
    def __init__(self, db: Database):
        self.db = db
        self.doc_manager = DocumentManager(db)
        self.query_engine = QueryEngine(db, self.doc_manager)
    
    def display_menu(self):
        print("\n=== Document Q&A System ===")
        print("1. Ingest Document")
        print("2. List Documents")
        print("3. Ask Question")
        print("4. View Query History")
        print("5. Delete Document")
        print("6. Exit")
    
    def get_user_input(self, prompt: str) -> str:
        return input(prompt).strip()
    
    def run(self):
        while True:
            self.display_menu()
            choice = self.get_user_input("Select option: ")
            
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
                print("Invalid option.")
    
    def _ingest_document(self):
        file_path = self.get_user_input("Enter file path: ")
        doc_name = self.get_user_input("Enter document name (or press Enter for auto): ")
        try:
            doc_id = self.doc_manager.ingest_document(file_path, doc_name if doc_name else None)
            print(f"Document ingested with ID: {doc_id}")
        except Exception as e:
            print(f"Error: {e}")
    
    def _list_documents(self):
        docs = self.doc_manager.list_documents()
        if not docs:
            print("No documents found.")
            return
        print("\nDocuments:")
        for doc_id, name, created_at in docs:
            print(f"  ID: {doc_id}, Name: {name}, Created: {created_at}")
    
    def _ask_question(self):
        self._list_documents()
        try:
            doc_id = int(self.get_user_input("Enter document ID: "))
            question = self.get_user_input("Enter your question: ")
            answer, relevance = self.query_engine.answer_question(question, doc_id)
            print(f"\nAnswer: {answer}")
            print(f"Relevance Score: {relevance:.2f}")
        except ValueError:
            print("Invalid input.")
        except Exception as e:
            print(f"Error: {e}")
    
    def _view_history(self):
        history = self.query_engine.get_query_history()
        if not history:
            print("No query history.")
            return
        print("\nQuery History:")
        for query_id, question, answer, doc_id, score, created_at in history:
            print(f"  Q: {question}")
            print(f"  A: {answer}")
            print(f"  Score: {score:.2f}, Time: {created_at}\n")
    
    def _delete_document(self):
        self._list_documents()
        try:
            doc_id = int(self.get_user_input("Enter document ID to delete: "))
            if self.doc_manager.delete_document(doc_id):
                print("Document deleted.")
            else:
                print("Document not found.")
        except ValueError:
            print("Invalid input.")

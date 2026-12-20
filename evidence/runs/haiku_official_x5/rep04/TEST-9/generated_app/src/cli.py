from src.database import Database
from src.document_manager import DocumentManager
from src.query_engine import QueryEngine

class CommandLineInterface:
    def __init__(self):
        self.db = Database()
        self.doc_manager = DocumentManager(self.db)
        self.query_engine = QueryEngine(self.db, self.doc_manager)

    def display_menu(self) -> None:
        """Display main menu."""
        print("\n=== Document Q&A System ===")
        print("1. Ingest Document")
        print("2. List Documents")
        print("3. Ask Question")
        print("4. View Query History")
        print("5. Delete Document")
        print("6. Exit")

    def get_user_input(self, prompt: str = "> ") -> str:
        """Get user input."""
        return input(prompt).strip()

    def run(self) -> None:
        """Run the CLI application."""
        while True:
            self.display_menu()
            choice = self.get_user_input("Select option: ")
            
            if choice == "1":
                file_path = self.get_user_input("Enter file path: ")
                title = self.get_user_input("Enter document title (optional): ")
                doc_id = self.doc_manager.ingest_document(file_path, title if title else None)
                if doc_id:
                    print(f"Document ingested with ID: {doc_id}")
                else:
                    print("Failed to ingest document.")
            
            elif choice == "2":
                docs = self.doc_manager.list_documents()
                if docs:
                    print("\nDocuments:")
                    for doc in docs:
                        print(f"  ID: {doc[0]}, Title: {doc[1]}, Created: {doc[2]}")
                else:
                    print("No documents found.")
            
            elif choice == "3":
                question = self.get_user_input("Enter your question: ")
                answer, relevance = self.query_engine.answer_question(question)
                print(f"\nAnswer: {answer}")
                print(f"Relevance Score: {relevance:.2f}")
            
            elif choice == "4":
                history = self.query_engine.get_query_history()
                if history:
                    print("\nQuery History:")
                    for q, a, r in history:
                        print(f"  Q: {q}")
                        print(f"  A: {a}")
                        print(f"  Score: {r:.2f}\n")
                else:
                    print("No query history.")
            
            elif choice == "5":
                doc_id = self.get_user_input("Enter document ID to delete: ")
                try:
                    if self.doc_manager.delete_document(int(doc_id)):
                        print("Document deleted.")
                    else:
                        print("Document not found.")
                except ValueError:
                    print("Invalid ID.")
            
            elif choice == "6":
                self.db.close()
                print("Goodbye!")
                break
            
            else:
                print("Invalid option.")

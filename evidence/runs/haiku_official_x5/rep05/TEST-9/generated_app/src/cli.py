from src.database import Database
from src.document_manager import DocumentManager
from src.query_engine import QueryEngine

class CLIHandler:
    def __init__(self):
        self.db = Database()
        self.doc_manager = DocumentManager(self.db)
        self.query_engine = QueryEngine(self.db)

    def display_menu(self) -> None:
        """Display main menu."""
        print("\n=== Document Q&A System ===")
        print("1. Add Document")
        print("2. List Documents")
        print("3. Ask Question")
        print("4. Delete Document")
        print("5. Exit")

    def get_user_input(self, prompt: str) -> str:
        """Get user input."""
        return input(prompt).strip()

    def run(self) -> None:
        """Run the CLI application."""
        while True:
            self.display_menu()
            choice = self.get_user_input("Select option: ")
            
            if choice == "1":
                file_path = self.get_user_input("Enter file path: ")
                title = self.get_user_input("Enter document title (or press Enter for auto): ")
                title = title if title else None
                doc_id = self.doc_manager.ingest_document(file_path, title)
                if doc_id:
                    print(f"Document added with ID {doc_id}")
                else:
                    print("Failed to add document.")
            
            elif choice == "2":
                docs = self.doc_manager.list_documents()
                if docs:
                    for doc in docs:
                        print(f"ID: {doc.id}, Title: {doc.title}")
                else:
                    print("No documents found.")
            
            elif choice == "3":
                question = self.get_user_input("Enter your question: ")
                answer, doc_id = self.query_engine.answer_question(question)
                print(f"Answer: {answer}")
            
            elif choice == "4":
                doc_id = self.get_user_input("Enter document ID to delete: ")
                try:
                    if self.doc_manager.delete_document(int(doc_id)):
                        print("Document deleted.")
                    else:
                        print("Document not found.")
                except ValueError:
                    print("Invalid ID.")
            
            elif choice == "5":
                self.db.close()
                print("Goodbye!")
                break
            
            else:
                print("Invalid option.")

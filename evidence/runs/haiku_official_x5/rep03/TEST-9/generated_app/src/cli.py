from src.database import Database
from src.document_manager import DocumentManager
from src.query_engine import QueryEngine
from src.utils import format_answer

class CLIHandler:
    def __init__(self, db: Database):
        self.db = db
        self.doc_manager = DocumentManager(db)
        self.query_engine = QueryEngine(db)

    def display_menu(self) -> None:
        """Display main menu."""
        print("\n=== Document Q&A System ===")
        print("1. Ingest Document")
        print("2. List Documents")
        print("3. Ask Question")
        print("4. Delete Document")
        print("5. Exit")
        print("=========================")

    def get_user_input(self, prompt: str) -> str:
        """Get user input."""
        return input(prompt).strip()

    def handle_ingest(self) -> None:
        """Handle document ingestion."""
        filepath = self.get_user_input("Enter file path: ")
        doc = self.doc_manager.ingest_document(filepath)
        if doc:
            print(f"Document '{doc.filename}' ingested successfully.")
        else:
            print("Failed to ingest document.")

    def handle_list(self) -> None:
        """Handle listing documents."""
        docs = self.doc_manager.list_documents()
        if not docs:
            print("No documents found.")
            return
        print("\nDocuments:")
        for doc in docs:
            print(f"  ID: {doc.id}, Name: {doc.filename}")

    def handle_question(self) -> None:
        """Handle question answering."""
        question = self.get_user_input("Enter your question: ")
        result = self.query_engine.answer_question(question)
        if result:
            print(f"\nQuestion: {result.question}")
            print(f"Answer: {format_answer(result.answer)}")

    def handle_delete(self) -> None:
        """Handle document deletion."""
        doc_id = self.get_user_input("Enter document ID to delete: ")
        try:
            if self.doc_manager.delete_document(int(doc_id)):
                print("Document deleted successfully.")
            else:
                print("Document not found.")
        except ValueError:
            print("Invalid document ID.")

    def run(self) -> None:
        """Run CLI loop."""
        while True:
            self.display_menu()
            choice = self.get_user_input("Select option: ")
            
            if choice == "1":
                self.handle_ingest()
            elif choice == "2":
                self.handle_list()
            elif choice == "3":
                self.handle_question()
            elif choice == "4":
                self.handle_delete()
            elif choice == "5":
                print("Exiting...")
                break
            else:
                print("Invalid option.")

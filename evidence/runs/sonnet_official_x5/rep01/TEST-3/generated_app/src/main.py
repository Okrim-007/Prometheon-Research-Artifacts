from src.database import DatabaseManager
from src.gui import NotesApplication


def main():
    """Application entry point."""
    # Initialize database manager
    db_manager = DatabaseManager("notes.db")
    db_manager.connect()
    db_manager.initialize_schema()
    
    # Launch GUI application
    app = NotesApplication(db_manager)
    app.run()
    
    # Cleanup
    db_manager.close()


if __name__ == "__main__":
    main()

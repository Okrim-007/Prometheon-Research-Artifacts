from src.database import DatabaseManager
from src.gui import NotesApplication


def main():
    """Application entry point."""
    # Initialize database
    db_manager = DatabaseManager('notes.db')
    db_manager.connect()
    db_manager.create_tables()
    
    # Launch GUI
    app = NotesApplication(db_manager)
    app.run()
    
    # Cleanup
    db_manager.close()


if __name__ == '__main__':
    main()

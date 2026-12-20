import tkinter as tk
import src.database as database
from src.gui import NotesApplication

def main():
    """Application entry point."""
    # Initialize database
    database.init_database()
    
    # Create and run GUI
    root = tk.Tk()
    app = NotesApplication(root)
    app.run()

if __name__ == "__main__":
    main()

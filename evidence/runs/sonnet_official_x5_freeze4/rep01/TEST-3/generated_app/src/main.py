import tkinter as tk
from src.database import init_database
from src.gui import NotesApp


def main():
    """Application entry point."""
    # Initialize database
    init_database()

    # Create and run GUI
    root = tk.Tk()
    app = NotesApp(root)
    app.run()


if __name__ == "__main__":
    main()

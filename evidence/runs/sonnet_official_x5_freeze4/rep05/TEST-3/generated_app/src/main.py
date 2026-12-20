import tkinter as tk
from src.database import init_database
from src.gui import MainWindow


def main():
    """Application entry point."""
    # Initialize database
    init_database()
    
    # Create and run GUI
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()

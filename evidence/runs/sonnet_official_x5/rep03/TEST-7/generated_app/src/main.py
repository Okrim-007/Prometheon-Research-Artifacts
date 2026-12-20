import tkinter as tk
from src.ui.main_window import MainWindow
from src.persistence.database import init_database


def main():
    """Application entry point and GUI initialization."""
    init_database()
    
    root = tk.Tk()
    app = MainWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()

import sys
import os
from database.db_manager import DatabaseManager
from gui.main_window import MainWindow
import tkinter as tk

def main():
    db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'app_data.db')
    db_manager = DatabaseManager(db_path)
    db_manager.initialize_schema()
    
    root = tk.Tk()
    app = MainWindow(root, db_manager)
    root.mainloop()

if __name__ == '__main__':
    main()

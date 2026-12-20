import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.database import init_database
from src.server import run_server

def main():
    """Application entry point."""
    print("Initializing database...")
    init_database()
    print("Database initialized.")
    
    print("Starting server...")
    run_server()

if __name__ == '__main__':
    main()

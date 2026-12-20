import sys
from src.database import init_database
from src.api import run_server

def main():
    print("Initializing database...")
    init_database()
    print("Database initialized.")
    
    try:
        run_server()
    except KeyboardInterrupt:
        print("\nServer stopped.")
        sys.exit(0)

if __name__ == '__main__':
    main()

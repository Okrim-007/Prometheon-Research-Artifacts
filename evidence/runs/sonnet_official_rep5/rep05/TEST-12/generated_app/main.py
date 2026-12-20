from src.database import init_database
from src.server import run_server

if __name__ == '__main__':
    print("Initializing database...")
    init_database()
    print("Database initialized.")
    print("Starting authentication server...")
    run_server()

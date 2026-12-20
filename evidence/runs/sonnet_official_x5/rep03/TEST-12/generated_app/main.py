from src.database import init_database
from src.server import run_server
from src.config import SERVER_PORT

if __name__ == '__main__':
    print("Initializing database...")
    init_database()
    print("Database initialized.")
    print(f"Starting server on port {SERVER_PORT}...")
    run_server()

from src.server import run_server
from src.database import init_database

if __name__ == '__main__':
    init_database()
    run_server()

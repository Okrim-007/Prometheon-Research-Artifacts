from database import init_database
from server import run_server

def main():
    print("Initializing database...")
    db = init_database()
    print("Database initialized.")
    
    print("Starting HTTP server...")
    run_server(db, host='localhost', port=8000)

if __name__ == '__main__':
    main()

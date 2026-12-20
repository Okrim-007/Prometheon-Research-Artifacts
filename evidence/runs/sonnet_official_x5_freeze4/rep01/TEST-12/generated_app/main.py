from src.server import run_server
from src.database import init_database
from src.config import Config

if __name__ == '__main__':
    print("Initializing Authentication System...")
    print(f"Database: {Config.DB_PATH}")
    print(f"Secret key file: {Config.SECRET_KEY_FILE}")
    
    init_database()
    print("Database initialized")
    
    secret_key = Config.get_secret_key()
    print(f"Secret key loaded ({len(secret_key)} chars)")
    
    run_server()

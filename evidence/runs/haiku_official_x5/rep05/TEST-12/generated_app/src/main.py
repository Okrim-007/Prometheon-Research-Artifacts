from src.database import init_db, close_db_connection
from src.api import create_app
from src.config import get_config

def main():
    config = get_config()
    init_db()
    app = create_app()
    try:
        app.run(host='127.0.0.1', port=5000, debug=False)
    finally:
        close_db_connection()

if __name__ == '__main__':
    main()

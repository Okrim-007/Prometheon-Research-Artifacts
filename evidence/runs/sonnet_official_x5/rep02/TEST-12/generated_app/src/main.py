from src.database import init_database
from src.api import create_app
from src.config import config

def main():
    print('Initializing database...')
    init_database()
    print(f'Database initialized at {config.db_path}')
    
    print('Starting Flask server...')
    app = create_app()
    app.run(host='127.0.0.1', port=5000, debug=False, threaded=False)

if __name__ == '__main__':
    main()

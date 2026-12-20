from src.database import init_database
from src.api import app
from src.cleanup import cleanup_expired_tokens

def main():
    print('Initializing database...')
    init_database()
    print('Database initialized.')
    
    print('Cleaning up expired tokens...')
    deleted = cleanup_expired_tokens()
    print(f'Deleted {deleted} expired tokens.')
    
    print('Starting Flask server on http://localhost:5000')
    app.run(host='localhost', port=5000, debug=False)

if __name__ == '__main__':
    main()

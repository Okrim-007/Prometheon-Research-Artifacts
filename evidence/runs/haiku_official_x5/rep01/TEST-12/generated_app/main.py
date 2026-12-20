from src.api import create_app
from src.database import init_db

def main():
    """Application entry point."""
    init_db()
    app = create_app()
    app.run(debug=False, host='127.0.0.1', port=5000)

if __name__ == '__main__':
    main()

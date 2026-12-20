from src.database import init_db
from src.api import create_app

def main():
    init_db()
    app = create_app()
    app.run(debug=True, host='127.0.0.1', port=5000)

if __name__ == '__main__':
    main()

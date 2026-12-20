import sys
from src.database import create_tables
from src.api import create_app

def main():
    try:
        create_tables()
        app = create_app()
        app.run(debug=True, host='127.0.0.1', port=5000)
    except Exception as e:
        print(f'Error: {e}', file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()

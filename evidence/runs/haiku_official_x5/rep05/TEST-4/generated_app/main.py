import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.app import create_app, init_db

if __name__ == '__main__':
    app = create_app()
    init_db()
    app.run(host='localhost', port=5000, debug=True)

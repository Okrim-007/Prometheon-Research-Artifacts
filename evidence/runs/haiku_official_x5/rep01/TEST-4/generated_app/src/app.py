from flask import Flask
from src.database import init_database, get_db_connection
from src.api import register_api_routes
import os

def create_app():
    app = Flask(__name__, static_folder='static', static_url_path='/static')
    app.config['DATABASE'] = 'app.db'
    
    with app.app_context():
        init_database()
    
    register_api_routes(app)
    
    @app.route('/')
    def index():
        return app.send_static_file('index.html')
    
    return app

def init_db():
    init_database()

if __name__ == '__main__':
    app = create_app()
    app.run(debug=False, host='localhost', port=5000)

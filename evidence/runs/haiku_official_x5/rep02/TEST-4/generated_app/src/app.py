from flask import Flask, render_template_string
from src.database import init_database
from src.api import register_api_routes
import os

def create_app():
    app = Flask(__name__, static_folder='src/static', static_url_path='/static')
    app.config['JSON_SORT_KEYS'] = False
    
    register_api_routes(app)
    
    @app.route('/')
    def index():
        with open(os.path.join('src', 'static', 'index.html'), 'r') as f:
            return f.read()
    
    return app

def init_db():
    init_database()

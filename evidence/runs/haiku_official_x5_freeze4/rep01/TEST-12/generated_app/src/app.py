from flask import Flask
from src.database import init_db
from src.routes import register_bp, login_bp, refresh_bp, logout_bp, protected_bp

def create_app():
    app = Flask(__name__)
    app.config['JSON_SORT_KEYS'] = False
    
    init_db()
    
    app.register_blueprint(register_bp)
    app.register_blueprint(login_bp)
    app.register_blueprint(refresh_bp)
    app.register_blueprint(logout_bp)
    app.register_blueprint(protected_bp)
    
    @app.errorhandler(404)
    def not_found(error):
        return {'error': 'Not found'}, 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return {'error': 'Internal server error'}, 500
    
    return app

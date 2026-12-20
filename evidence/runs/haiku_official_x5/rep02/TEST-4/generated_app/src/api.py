from flask import Blueprint, request, jsonify
from src.database import get_db_connection, close_db_connection
from src.models import save_text_entry, get_entries_by_session, create_session
import json
from uuid import uuid4

api_bp = Blueprint('api', __name__, url_prefix='/api')

@api_bp.route('/submit', methods=['POST'])
def submit_text():
    data = request.get_json()
    text_content = data.get('text', '').strip()
    session_id = data.get('session_id')
    
    if not text_content:
        return jsonify({'error': 'Text content is required'}), 400
    
    if not session_id:
        session_id = str(uuid4())
        create_session(session_id)
    
    entry = save_text_entry(text_content, session_id)
    return jsonify({
        'success': True,
        'entry': entry.to_dict(),
        'session_id': session_id
    }), 201

@api_bp.route('/entries', methods=['GET'])
def get_entries():
    session_id = request.args.get('session_id')
    
    if not session_id:
        return jsonify({'error': 'session_id is required'}), 400
    
    entries = get_entries_by_session(session_id)
    return jsonify({
        'entries': [entry.to_dict() for entry in entries],
        'session_id': session_id
    }), 200

def register_api_routes(app):
    app.register_blueprint(api_bp)

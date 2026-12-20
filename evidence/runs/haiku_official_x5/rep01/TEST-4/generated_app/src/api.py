from flask import request, jsonify
from src.database import create_text_entry, get_entries_by_session, create_session
import json

def register_api_routes(app):
    @app.route('/api/session', methods=['POST'])
    def new_session():
        session_id = create_session()
        return jsonify({'session_id': session_id}), 201
    
    @app.route('/api/submit', methods=['POST'])
    def submit_text():
        data = request.get_json()
        session_id = data.get('session_id')
        text_content = data.get('text')
        
        if not session_id or not text_content:
            return jsonify({'error': 'Missing session_id or text'}), 400
        
        entry_id = create_text_entry(session_id, text_content)
        return jsonify({'id': entry_id, 'text': text_content}), 201
    
    @app.route('/api/entries', methods=['GET'])
    def get_entries():
        session_id = request.args.get('session_id')
        
        if not session_id:
            return jsonify({'error': 'Missing session_id'}), 400
        
        entries = get_entries_by_session(session_id)
        return jsonify({'entries': entries}), 200

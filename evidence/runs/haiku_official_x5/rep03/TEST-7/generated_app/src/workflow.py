from src.database import Database
from src.api_client import fetch_data
from src.formatter import render_display
from src.api_manager import APIManager

def fetch_and_display_flow(db, source_id):
    source = db.get_api_source(source_id)
    if not source:
        return None, "Source not found"
    
    response_body, error_msg = fetch_data(source.url, source.method, source.headers)
    
    db.add_fetched_data(source_id, response_body, error_msg)
    
    rendered = render_display(response_body, error_msg)
    db.add_display_cache(source_id, rendered)
    
    return rendered, error_msg

def manage_api_sources_flow(db, action, source_id=None, name=None, url=None, method=None, headers=None):
    manager = APIManager(db)
    
    if action == 'add':
        return manager.add_source(name, url, method, headers)
    elif action == 'list':
        return manager.list_sources(), None
    elif action == 'update':
        return manager.update_source(source_id, name, url, method, headers)
    elif action == 'delete':
        return manager.delete_source(source_id)
    else:
        return None, "Unknown action"

def handle_fetch_error(error_msg):
    return f"Fetch failed: {error_msg}"

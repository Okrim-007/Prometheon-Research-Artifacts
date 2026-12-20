from src.database import Database
from src.api_client import APIClient
from src.formatter import Formatter
from datetime import datetime

class FetchEngine:
    def __init__(self, db, api_client=None, formatter=None):
        self.db = db
        self.api_client = api_client or APIClient()
        self.formatter = formatter or Formatter()
    
    def fetch_and_display(self, source_id):
        source = self.db.get_source(source_id)
        if not source:
            return False, "Source not found"
        
        response = self.api_client.fetch_data(source['url'])
        is_valid, error_msg = self.api_client.validate_response(response)
        
        if not is_valid:
            self.db.add_fetch_record(source_id, error_message=error_msg, status_code=response.get('status_code'))
            return False, error_msg
        
        self.db.add_fetch_record(source_id, response_body=response['body'], status_code=response['status_code'])
        
        formatted = self.formatter.format_data(response['body'])
        self.db.cache_display(source_id, formatted)
        
        return True, formatted
    
    def handle_error(self, source_id, error_message):
        self.db.add_fetch_record(source_id, error_message=error_message)
        return error_message

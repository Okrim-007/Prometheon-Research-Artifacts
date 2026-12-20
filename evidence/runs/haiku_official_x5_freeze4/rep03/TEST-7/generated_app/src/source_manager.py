from urllib.parse import urlparse
from src.database import Database

class SourceManager:
    def __init__(self, db):
        self.db = db
    
    def validate_url(self, url):
        try:
            result = urlparse(url)
            return all([result.scheme, result.netloc])
        except:
            return False
    
    def add_source(self, name, url):
        if not self.validate_url(url):
            return False, "Invalid URL format"
        
        try:
            self.db.add_api_source(name, url)
            return True, f"Source '{name}' added successfully"
        except Exception as e:
            return False, f"Error adding source: {str(e)}"
    
    def list_sources(self):
        return self.db.get_api_sources()
    
    def update_source(self, source_id, name, url):
        if not self.validate_url(url):
            return False, "Invalid URL format"
        
        try:
            self.db.update_api_source(source_id, name, url)
            return True, f"Source updated successfully"
        except Exception as e:
            return False, f"Error updating source: {str(e)}"
    
    def delete_source(self, source_id):
        try:
            self.db.delete_api_source(source_id)
            return True, "Source deleted successfully"
        except Exception as e:
            return False, f"Error deleting source: {str(e)}"

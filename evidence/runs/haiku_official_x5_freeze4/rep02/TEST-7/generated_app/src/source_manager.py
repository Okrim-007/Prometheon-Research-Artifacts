from urllib.parse import urlparse
from src.database import Database

class SourceManager:
    def __init__(self, db):
        self.db = db
    
    def validate_url(self, url):
        try:
            result = urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except Exception:
            return False
    
    def add_source(self, name, url):
        if not name or not name.strip():
            return False, "Name cannot be empty"
        if not url or not url.strip():
            return False, "URL cannot be empty"
        if not self.validate_url(url):
            return False, "Invalid URL format (must be http or https)"
        
        try:
            self.db.add_api_source(name.strip(), url.strip())
            return True, f"Source '{name}' added successfully"
        except Exception as e:
            return False, f"Error adding source: {str(e)}"
    
    def list_sources(self):
        try:
            sources = self.db.list_api_sources()
            return True, sources
        except Exception as e:
            return False, f"Error listing sources: {str(e)}"
    
    def update_source(self, source_id, name, url):
        if not name or not name.strip():
            return False, "Name cannot be empty"
        if not url or not url.strip():
            return False, "URL cannot be empty"
        if not self.validate_url(url):
            return False, "Invalid URL format (must be http or https)"
        
        try:
            self.db.update_api_source(source_id, name.strip(), url.strip())
            return True, f"Source updated successfully"
        except Exception as e:
            return False, f"Error updating source: {str(e)}"
    
    def delete_source(self, source_id):
        try:
            self.db.delete_api_source(source_id)
            return True, "Source deleted successfully"
        except Exception as e:
            return False, f"Error deleting source: {str(e)}"

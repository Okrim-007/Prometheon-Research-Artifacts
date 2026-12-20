from urllib.parse import urlparse
from src.database import Database

class SourceManager:
    def __init__(self, db):
        self.db = db
    
    def validate_url(self, url):
        try:
            result = urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except:
            return False
    
    def add_source(self, name, url):
        if not name or not name.strip():
            raise ValueError("Source name cannot be empty")
        if not url or not url.strip():
            raise ValueError("URL cannot be empty")
        if not self.validate_url(url):
            raise ValueError("Invalid URL format. Must start with http:// or https://")
        
        try:
            self.db.add_api_source(name.strip(), url.strip())
            return True
        except Exception as e:
            raise ValueError(f"Failed to add source: {str(e)}")
    
    def list_sources(self):
        return self.db.get_api_sources()
    
    def update_source(self, source_id, name, url):
        if not name or not name.strip():
            raise ValueError("Source name cannot be empty")
        if not url or not url.strip():
            raise ValueError("URL cannot be empty")
        if not self.validate_url(url):
            raise ValueError("Invalid URL format")
        
        self.db.update_api_source(source_id, name.strip(), url.strip())
    
    def delete_source(self, source_id):
        self.db.delete_api_source(source_id)

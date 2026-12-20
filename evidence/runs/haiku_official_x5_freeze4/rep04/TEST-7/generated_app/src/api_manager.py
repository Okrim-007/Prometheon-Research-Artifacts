from src.database import Database
import urllib.parse

class APIManager:
    def __init__(self, db):
        self.db = db
    
    def validate_url(self, url):
        try:
            result = urllib.parse.urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except Exception:
            return False
    
    def add_source(self, name, url):
        if not name or not name.strip():
            return False, "Name cannot be empty"
        if not url or not url.strip():
            return False, "URL cannot be empty"
        if not self.validate_url(url):
            return False, "Invalid URL format"
        try:
            source_id = self.db.add_source(name.strip(), url.strip())
            return True, f"Source added with ID {source_id}"
        except Exception as e:
            return False, str(e)
    
    def list_sources(self):
        return self.db.list_sources()
    
    def update_source(self, source_id, name=None, url=None):
        if url and not self.validate_url(url):
            return False, "Invalid URL format"
        try:
            self.db.update_source(source_id, name, url)
            return True, "Source updated"
        except Exception as e:
            return False, str(e)
    
    def delete_source(self, source_id):
        try:
            self.db.delete_source(source_id)
            return True, "Source deleted"
        except Exception as e:
            return False, str(e)

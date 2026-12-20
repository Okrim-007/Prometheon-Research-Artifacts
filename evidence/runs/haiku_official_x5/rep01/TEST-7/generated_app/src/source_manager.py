import urllib.parse
from src.database import Database, APISource

class SourceManager:
    def __init__(self, db):
        self.db = db
    
    def add_source(self, name, url):
        if not self.validate_url(url):
            return False, "Invalid URL format"
        
        try:
            APISource.create(self.db, name, url)
            return True, f"Source '{name}' added successfully"
        except Exception as e:
            return False, f"Error adding source: {str(e)}"
    
    def list_sources(self):
        try:
            sources = APISource.get_all(self.db)
            return True, sources
        except Exception as e:
            return False, f"Error listing sources: {str(e)}"
    
    def update_source(self, source_id, name, url):
        if not self.validate_url(url):
            return False, "Invalid URL format"
        
        try:
            APISource.update(self.db, source_id, name, url)
            return True, f"Source updated successfully"
        except Exception as e:
            return False, f"Error updating source: {str(e)}"
    
    def delete_source(self, source_id):
        try:
            APISource.delete(self.db, source_id)
            return True, "Source deleted successfully"
        except Exception as e:
            return False, f"Error deleting source: {str(e)}"
    
    def validate_url(self, url):
        try:
            result = urllib.parse.urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except Exception:
            return False

def add_source(db, name, url):
    manager = SourceManager(db)
    return manager.add_source(name, url)

def list_sources(db):
    manager = SourceManager(db)
    return manager.list_sources()

def update_source(db, source_id, name, url):
    manager = SourceManager(db)
    return manager.update_source(source_id, name, url)

def delete_source(db, source_id):
    manager = SourceManager(db)
    return manager.delete_source(source_id)

def validate_url(url):
    manager = SourceManager(None)
    return manager.validate_url(url)

import urllib.parse
from typing import Optional, List, Dict, Any
from src.database import Database, APISource

class SourceManager:
    def __init__(self, db: Database):
        self.db = db
    
    def add_source(self, name: str, url: str) -> tuple[bool, str]:
        if not self.validate_url(url):
            return False, "Invalid URL format"
        try:
            source_id = APISource.create(self.db, name, url)
            return True, f"Source '{name}' added with ID {source_id}"
        except Exception as e:
            return False, f"Error adding source: {str(e)}"
    
    def list_sources(self) -> List[Dict[str, Any]]:
        return APISource.get_all(self.db)
    
    def update_source(self, source_id: int, name: str, url: str) -> tuple[bool, str]:
        if not self.validate_url(url):
            return False, "Invalid URL format"
        try:
            APISource.update(self.db, source_id, name, url)
            return True, f"Source {source_id} updated"
        except Exception as e:
            return False, f"Error updating source: {str(e)}"
    
    def delete_source(self, source_id: int) -> tuple[bool, str]:
        try:
            APISource.delete(self.db, source_id)
            return True, f"Source {source_id} deleted"
        except Exception as e:
            return False, f"Error deleting source: {str(e)}"
    
    def validate_url(self, url: str) -> bool:
        try:
            result = urllib.parse.urlparse(url)
            return all([result.scheme in ['http', 'https'], result.netloc])
        except:
            return False

def add_source(db: Database, name: str, url: str) -> tuple[bool, str]:
    manager = SourceManager(db)
    return manager.add_source(name, url)

def list_sources(db: Database) -> List[Dict[str, Any]]:
    manager = SourceManager(db)
    return manager.list_sources()

def update_source(db: Database, source_id: int, name: str, url: str) -> tuple[bool, str]:
    manager = SourceManager(db)
    return manager.update_source(source_id, name, url)

def delete_source(db: Database, source_id: int) -> tuple[bool, str]:
    manager = SourceManager(db)
    return manager.delete_source(source_id)

def validate_url(url: str) -> bool:
    manager = SourceManager(None)
    return manager.validate_url(url)

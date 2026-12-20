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
            return {'success': False, 'error': 'Name cannot be empty'}
        if not url or not url.strip():
            return {'success': False, 'error': 'URL cannot be empty'}
        if not self.validate_url(url):
            return {'success': False, 'error': 'Invalid URL format'}
        
        try:
            source_id = self.db.add_api_source(name.strip(), url.strip())
            return {'success': True, 'source_id': source_id}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def list_sources(self):
        try:
            sources = self.db.list_api_sources()
            return {'success': True, 'sources': sources}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def update_source(self, source_id, name=None, url=None):
        if url and not self.validate_url(url):
            return {'success': False, 'error': 'Invalid URL format'}
        
        try:
            self.db.update_api_source(source_id, name, url)
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def delete_source(self, source_id):
        try:
            self.db.delete_api_source(source_id)
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}

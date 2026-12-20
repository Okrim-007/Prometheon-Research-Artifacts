from urllib.parse import urlparse
from src.database import Database

class APIManager:
    def __init__(self, db):
        self.db = db

    def add_source(self, name, url, method='GET', headers=None):
        if not validate_url(url):
            return None, "Invalid URL format"
        try:
            source_id = self.db.add_api_source(name, url, method, headers)
            return source_id, None
        except Exception as e:
            return None, str(e)

    def list_sources(self):
        return self.db.list_api_sources()

    def update_source(self, source_id, name=None, url=None, method=None, headers=None):
        if url and not validate_url(url):
            return False, "Invalid URL format"
        try:
            result = self.db.update_api_source(source_id, name, url, method, headers)
            return result, None if result else "Source not found"
        except Exception as e:
            return False, str(e)

    def delete_source(self, source_id):
        try:
            self.db.delete_api_source(source_id)
            return True, None
        except Exception as e:
            return False, str(e)

def validate_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme in ['http', 'https'], result.netloc])
    except Exception:
        return False

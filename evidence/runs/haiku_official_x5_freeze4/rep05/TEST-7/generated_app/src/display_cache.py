from datetime import datetime
from src.database import Database

class DisplayCacheManager:
    def __init__(self, db):
        self.db = db
    
    def cache_display(self, source_id, formatted_output):
        self.db.cache_display(source_id, formatted_output)
    
    def get_cached_display(self, source_id):
        result = self.db.get_cached_display(source_id)
        if result:
            return {
                'output': result[0],
                'cached_at': result[1]
            }
        return None
    
    def clear_cache(self, source_id):
        self.db.cache_display(source_id, "")

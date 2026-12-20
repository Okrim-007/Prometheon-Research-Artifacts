from datetime import datetime
from src.database import Database

class DisplayCacheManager:
    def __init__(self, db):
        self.db = db
    
    def cache_display(self, source_id, cached_output):
        try:
            self.db.cache_display(source_id, cached_output)
            return True, "Display cached successfully"
        except Exception as e:
            return False, f"Error caching display: {str(e)}"
    
    def get_cached_display(self, source_id):
        try:
            result = self.db.get_cached_display(source_id)
            if result:
                cached_output, last_rendered = result
                return True, (cached_output, last_rendered)
            else:
                return False, "No cached display found"
        except Exception as e:
            return False, f"Error retrieving cache: {str(e)}"
    
    def clear_cache(self, source_id):
        try:
            self.db.clear_cache(source_id)
            return True, "Cache cleared successfully"
        except Exception as e:
            return False, f"Error clearing cache: {str(e)}"

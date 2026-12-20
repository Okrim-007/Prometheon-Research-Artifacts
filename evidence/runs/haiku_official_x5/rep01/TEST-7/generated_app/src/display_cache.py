from datetime import datetime
from src.database import DisplayCache

class DisplayCacheManager:
    def __init__(self, db):
        self.db = db
    
    def cache_display(self, source_id, formatted_output):
        try:
            DisplayCache.create(self.db, source_id, formatted_output)
            return True, "Display cached"
        except Exception as e:
            return False, f"Error caching display: {str(e)}"
    
    def get_cached_display(self, source_id):
        try:
            cached = DisplayCache.get(self.db, source_id)
            if cached:
                return True, cached
            return False, "No cached display found"
        except Exception as e:
            return False, f"Error retrieving cache: {str(e)}"
    
    def clear_cache(self, source_id):
        try:
            self.db.execute('DELETE FROM DisplayCache WHERE source_id = ?', (source_id,))
            return True, "Cache cleared"
        except Exception as e:
            return False, f"Error clearing cache: {str(e)}"

def cache_display(db, source_id, formatted_output):
    manager = DisplayCacheManager(db)
    return manager.cache_display(source_id, formatted_output)

def get_cached_display(db, source_id):
    manager = DisplayCacheManager(db)
    return manager.get_cached_display(source_id)

def clear_cache(db, source_id):
    manager = DisplayCacheManager(db)
    return manager.clear_cache(source_id)

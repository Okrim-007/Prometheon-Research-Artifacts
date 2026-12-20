from datetime import datetime
from src.database import Database

class DisplayCacheManager:
    def __init__(self, db):
        self.db = db
    
    def cache_display(self, source_id, formatted_output):
        try:
            self.db.cache_display(source_id, formatted_output)
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def get_cached_display(self, source_id):
        try:
            cached = self.db.get_cached_display(source_id)
            if cached:
                return {'success': True, 'cached': cached}
            return {'success': False, 'error': 'No cached display'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def clear_cache(self, source_id):
        try:
            self.db.cache_display(source_id, '')
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}

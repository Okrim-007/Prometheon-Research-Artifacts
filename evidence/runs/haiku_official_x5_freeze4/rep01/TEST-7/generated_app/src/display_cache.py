from datetime import datetime
from typing import Optional, Dict, Any
from src.database import Database, DisplayCache

class DisplayCacheManager:
    def __init__(self, db: Database):
        self.db = db
    
    def cache_display(self, source_id: int, formatted_output: str):
        DisplayCache.cache(self.db, source_id, formatted_output)
    
    def get_cached_display(self, source_id: int) -> Optional[Dict[str, Any]]:
        return DisplayCache.get(self.db, source_id)
    
    def clear_cache(self, source_id: int):
        DisplayCache.clear(self.db, source_id)

def cache_display(db: Database, source_id: int, formatted_output: str):
    manager = DisplayCacheManager(db)
    manager.cache_display(source_id, formatted_output)

def get_cached_display(db: Database, source_id: int) -> Optional[Dict[str, Any]]:
    manager = DisplayCacheManager(db)
    return manager.get_cached_display(source_id)

def clear_cache(db: Database, source_id: int):
    manager = DisplayCacheManager(db)
    manager.clear_cache(source_id)

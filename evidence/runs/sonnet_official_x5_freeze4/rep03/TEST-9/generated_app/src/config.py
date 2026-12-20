import os
from pathlib import Path


class Config:
    """Configuration management for the document QA application."""
    
    def __init__(self):
        self.app_dir = Path.home() / ".docqa"
        self.db_path = self.app_dir / "docqa.db"
        self.chunk_size = 500
        self.chunk_overlap = 50
        self.max_results = 10
        
    def ensure_app_dir(self):
        """Ensure application directory exists."""
        self.app_dir.mkdir(parents=True, exist_ok=True)
        
    def get_db_path(self):
        """Get database path as string."""
        return str(self.db_path)


_config = Config()


def get_config():
    """Get global configuration instance."""
    return _config

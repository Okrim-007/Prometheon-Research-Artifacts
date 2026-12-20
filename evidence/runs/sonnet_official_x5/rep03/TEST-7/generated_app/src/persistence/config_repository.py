from typing import Optional
from src.persistence.database import get_connection
from src.models.api_configuration import ApiConfiguration


class ConfigRepository:
    """Data access layer for ApiConfiguration entity."""
    
    def get_active_config(self) -> Optional[ApiConfiguration]:
        """Retrieve the most recent configuration."""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, api_url, api_key, timeout_seconds
            FROM api_configuration
            ORDER BY id DESC
            LIMIT 1
        """)
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return ApiConfiguration(
                id=row[0],
                api_url=row[1],
                api_key=row[2],
                timeout_seconds=row[3]
            )
        return None
    
    def save_config(self, config: ApiConfiguration) -> ApiConfiguration:
        """Save a new configuration."""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO api_configuration (api_url, api_key, timeout_seconds)
            VALUES (?, ?, ?)
        """, (config.api_url, config.api_key, config.timeout_seconds))
        
        config.id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return config
    
    def update_config(self, config: ApiConfiguration) -> None:
        """Update an existing configuration."""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            UPDATE api_configuration
            SET api_url = ?, api_key = ?, timeout_seconds = ?
            WHERE id = ?
        """, (config.api_url, config.api_key, config.timeout_seconds, config.id))
        
        conn.commit()
        conn.close()

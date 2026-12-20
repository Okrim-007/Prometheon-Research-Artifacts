from typing import List
from datetime import datetime
from src.persistence.database import get_connection
from src.models.fetched_data import FetchedData


class DataRepository:
    """Data access layer for FetchedData entity."""
    
    def save_fetched_data(self, data: FetchedData) -> FetchedData:
        """Save a new fetched data record."""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO fetched_data (timestamp, url, status_code, response_body, error_message)
            VALUES (?, ?, ?, ?, ?)
        """, (
            data.timestamp.isoformat(),
            data.url,
            data.status_code,
            data.response_body,
            data.error_message
        ))
        
        data.id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return data
    
    def get_all_fetched_data(self) -> List[FetchedData]:
        """Retrieve all fetched data records ordered by timestamp descending."""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, timestamp, url, status_code, response_body, error_message
            FROM fetched_data
            ORDER BY timestamp DESC
        """)
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            result.append(FetchedData(
                id=row[0],
                timestamp=datetime.fromisoformat(row[1]),
                url=row[2],
                status_code=row[3],
                response_body=row[4],
                error_message=row[5]
            ))
        
        return result
    
    def get_recent_fetched_data(self, limit: int = 10) -> List[FetchedData]:
        """Retrieve the most recent fetched data records."""
        conn = get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, timestamp, url, status_code, response_body, error_message
            FROM fetched_data
            ORDER BY timestamp DESC
            LIMIT ?
        """, (limit,))
        
        rows = cursor.fetchall()
        conn.close()
        
        result = []
        for row in rows:
            result.append(FetchedData(
                id=row[0],
                timestamp=datetime.fromisoformat(row[1]),
                url=row[2],
                status_code=row[3],
                response_body=row[4],
                error_message=row[5]
            ))
        
        return result

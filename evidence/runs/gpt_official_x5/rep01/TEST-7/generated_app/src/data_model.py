import sqlite3
from datetime import datetime
from typing import Optional, List


class APIData:
    def __init__(self, id: int, content: str, timestamp: datetime):
        self.id = id
        self.content = content
        self.timestamp = timestamp


class DataStore:
    def __init__(self, db_path: str = "data_cache.db"):
        self.db_path = db_path
        self._conn = sqlite3.connect(self.db_path)
        self._conn.execute("""
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY,
                content TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)
        self._conn.commit()

    def close(self) -> None:
        self._conn.close()

    def save_data(self, data: APIData) -> None:
        self._conn.execute(
            "INSERT OR REPLACE INTO api_data (id, content, timestamp) VALUES (?, ?, ?)",
            (data.id, data.content, data.timestamp.isoformat())
        )
        self._conn.commit()

    def load_data(self, id: int) -> Optional[APIData]:
        cursor = self._conn.execute(
            "SELECT id, content, timestamp FROM api_data WHERE id = ?",
            (id,)
        )
        row = cursor.fetchone()
        if row is None:
            return None
        id_, content, timestamp_str = row
        timestamp = datetime.fromisoformat(timestamp_str)
        return APIData(id_, content, timestamp)

    def load_all_data(self) -> List[APIData]:
        cursor = self._conn.execute(
            "SELECT id, content, timestamp FROM api_data ORDER BY timestamp DESC"
        )
        results = []
        for row in cursor:
            id_, content, timestamp_str = row
            timestamp = datetime.fromisoformat(timestamp_str)
            results.append(APIData(id_, content, timestamp))
        return results

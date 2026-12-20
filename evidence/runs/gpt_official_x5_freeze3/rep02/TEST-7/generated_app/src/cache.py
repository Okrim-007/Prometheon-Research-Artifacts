import sqlite3
from datetime import datetime
from typing import Optional

from src.models import APIData


class CacheManager:
    def __init__(self, db_path: str = "cache.db"):
        self.db_path = db_path
        self._conn = sqlite3.connect(self.db_path)
        self._create_table()

    def _create_table(self) -> None:
        cursor = self._conn.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS api_cache (
                id INTEGER PRIMARY KEY,
                timestamp TEXT NOT NULL,
                content TEXT NOT NULL
            )
            """
        )
        self._conn.commit()

    def store(self, data: APIData) -> None:
        cursor = self._conn.cursor()
        cursor.execute(
            "REPLACE INTO api_cache (id, timestamp, content) VALUES (?, ?, ?)"
            , (data.id, data.timestamp.isoformat(), data.content)
        )
        self._conn.commit()

    def retrieve(self, id_: int) -> Optional[APIData]:
        cursor = self._conn.cursor()
        cursor.execute("SELECT id, timestamp, content FROM api_cache WHERE id = ?", (id_,))
        row = cursor.fetchone()
        if row is None:
            return None
        id_fetched, timestamp_str, content = row
        try:
            timestamp = datetime.fromisoformat(timestamp_str)
        except ValueError:
            timestamp = datetime.utcnow()
        return APIData(id=id_fetched, timestamp=timestamp, content=content)

    def close(self) -> None:
        self._conn.close()

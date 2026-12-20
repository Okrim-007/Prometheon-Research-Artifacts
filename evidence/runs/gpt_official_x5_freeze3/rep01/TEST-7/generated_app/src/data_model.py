import sqlite3
from datetime import datetime
from typing import Optional, List, Any


class APIData:
    def __init__(self, id: int, content: Any, timestamp: datetime):
        self.id = id
        self.content = content
        self.timestamp = timestamp

    def __repr__(self) -> str:
        return f"APIData(id={self.id}, timestamp={self.timestamp.isoformat()}, content={self.content})"


class DataStore:
    def __init__(self, use_sqlite: bool = False, db_path: Optional[str] = None):
        self.use_sqlite = use_sqlite
        self._data: List[APIData] = []
        self.conn: Optional[sqlite3.Connection] = None

        if self.use_sqlite:
            if db_path is None:
                db_path = "data_cache.db"
            self.conn = sqlite3.connect(db_path)
            self._initialize_db()

    def _initialize_db(self) -> None:
        assert self.conn is not None
        c = self.conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS api_data (
                id INTEGER PRIMARY KEY,
                content TEXT NOT NULL,
                timestamp TEXT NOT NULL
            )
        """)
        self.conn.commit()

    def add(self, data: APIData) -> None:
        if self.use_sqlite and self.conn is not None:
            c = self.conn.cursor()
            c.execute(
                "INSERT OR REPLACE INTO api_data (id, content, timestamp) VALUES (?, ?, ?)",
                (data.id, str(data.content), data.timestamp.isoformat())
            )
            self.conn.commit()
        else:
            # In-memory store
            # Replace if id exists
            for i, existing in enumerate(self._data):
                if existing.id == data.id:
                    self._data[i] = data
                    return
            self._data.append(data)

    def get_all(self) -> List[APIData]:
        if self.use_sqlite and self.conn is not None:
            c = self.conn.cursor()
            c.execute("SELECT id, content, timestamp FROM api_data ORDER BY timestamp DESC")
            rows = c.fetchall()
            result = []
            for row in rows:
                id_, content, timestamp_str = row
                timestamp = datetime.fromisoformat(timestamp_str)
                # content was stored as str, try to eval safely or keep as string
                # For safety, keep as string
                result.append(APIData(id_, content, timestamp))
            return result
        else:
            return sorted(self._data, key=lambda d: d.timestamp, reverse=True)

    def close(self) -> None:
        if self.conn:
            self.conn.close()
            self.conn = None

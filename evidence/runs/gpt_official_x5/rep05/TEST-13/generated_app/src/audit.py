import sqlite3
from datetime import datetime, timezone
from typing import List, Optional
from src.entities import AuditTrailEntry

class AuditTrailManager:
    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path
        self.entries: List[AuditTrailEntry] = []
        self.conn = None
        if db_path:
            self.conn = sqlite3.connect(db_path)
            self._init_db()

    def _init_db(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                event_time TEXT NOT NULL,
                event_type TEXT NOT NULL,
                description TEXT NOT NULL,
                transaction_id TEXT
            )
        ''')
        self.conn.commit()

    def add_entry(self, event_type: str, description: str, transaction_id: Optional[str] = None) -> None:
        event_time = datetime.now(timezone.utc).isoformat()
        entry = AuditTrailEntry(event_time=event_time, event_type=event_type, description=description, transaction_id=transaction_id)
        self.entries.append(entry)
        if self.conn:
            cursor = self.conn.cursor()
            cursor.execute(
                'INSERT INTO audit_trail (event_time, event_type, description, transaction_id) VALUES (?, ?, ?, ?)',
                (entry.event_time, entry.event_type, entry.description, entry.transaction_id)
            )
            self.conn.commit()

    def close(self):
        if self.conn:
            self.conn.close()

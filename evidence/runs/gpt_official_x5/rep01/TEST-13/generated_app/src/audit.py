import sqlite3
from typing import List, Optional
from src.entities import AuditTrailEntry
import uuid

class AuditTrailManager:
    def __init__(self, db_path: Optional[str] = None):
        self.entries: List[AuditTrailEntry] = []
        self.db_path = db_path
        self.conn = None
        if db_path:
            self.conn = sqlite3.connect(db_path)
            self._create_table()

    def _create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                event_id TEXT PRIMARY KEY,
                transaction_id TEXT,
                event_type TEXT NOT NULL,
                event_timestamp TEXT NOT NULL,
                details TEXT
            )
        ''')
        self.conn.commit()

    def add_entry(self, transaction_id: Optional[str], event_type: str, event_timestamp: str, details: Optional[str] = None) -> AuditTrailEntry:
        event_id = str(uuid.uuid4())
        entry = AuditTrailEntry(
            event_id=event_id,
            transaction_id=transaction_id,
            event_type=event_type,
            event_timestamp=event_timestamp,
            details=details
        )
        self.entries.append(entry)
        if self.conn:
            self._persist_entry(entry)
        return entry

    def _persist_entry(self, entry: AuditTrailEntry):
        cursor = self.conn.cursor()
        cursor.execute('''
            INSERT INTO audit_trail (event_id, transaction_id, event_type, event_timestamp, details)
            VALUES (?, ?, ?, ?, ?)
        ''', (entry.event_id, entry.transaction_id, entry.event_type, entry.event_timestamp, entry.details))
        self.conn.commit()

    def get_all_entries(self) -> List[AuditTrailEntry]:
        return self.entries

    def close(self):
        if self.conn:
            self.conn.close()

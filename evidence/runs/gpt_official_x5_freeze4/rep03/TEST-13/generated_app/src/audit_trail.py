import sqlite3
from datetime import datetime
from typing import List, Optional
from src.entities import AuditTrailEntry
import uuid

class AuditTrailManager:
    def __init__(self, db_path: Optional[str] = None):
        self.entries: List[AuditTrailEntry] = []
        self.db_path = db_path
        if db_path:
            self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                entry_id TEXT PRIMARY KEY,
                timestamp TEXT NOT NULL,
                action TEXT NOT NULL,
                details TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()

    def add_entry(self, action: str, details: str) -> AuditTrailEntry:
        entry = AuditTrailEntry(
            entry_id=str(uuid.uuid4()),
            timestamp=datetime.utcnow(),
            action=action,
            details=details
        )
        self.entries.append(entry)
        if self.db_path:
            self._persist_entry(entry)
        return entry

    def _persist_entry(self, entry: AuditTrailEntry) -> None:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute(
            'INSERT INTO audit_trail (entry_id, timestamp, action, details) VALUES (?, ?, ?, ?)',
            (entry.entry_id, entry.timestamp.isoformat(), entry.action, entry.details)
        )
        conn.commit()
        conn.close()

    def get_all_entries(self) -> List[AuditTrailEntry]:
        return list(self.entries)

import sqlite3
from datetime import datetime
from typing import Optional, List
from src.entities import AuditTrailEntry

class AuditTrailManager:
    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path
        self.entries: List[AuditTrailEntry] = []
        if self.db_path:
            self._init_db()

    def _init_db(self) -> None:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                transaction_id TEXT,
                timestamp TEXT NOT NULL,
                details TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def add_entry(self, action: str, transaction_id: Optional[str], details: Optional[str] = None) -> None:
        entry = AuditTrailEntry(
            action=action,
            transaction_id=transaction_id,
            timestamp=datetime.utcnow(),
            details=details
        )
        self.entries.append(entry)
        if self.db_path:
            self._persist_entry(entry)

    def _persist_entry(self, entry: AuditTrailEntry) -> None:
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute(
            'INSERT INTO audit_trail (action, transaction_id, timestamp, details) VALUES (?, ?, ?, ?)',
            (entry.action, entry.transaction_id, entry.timestamp.isoformat(), entry.details)
        )
        conn.commit()
        conn.close()

    def get_all_entries(self) -> List[AuditTrailEntry]:
        return list(self.entries)

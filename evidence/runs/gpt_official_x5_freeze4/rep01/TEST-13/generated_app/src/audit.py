import sqlite3
from datetime import datetime
from typing import List, Optional
from src.entities import AuditTrailEntry


def log_audit_entry(conn: Optional[sqlite3.Connection], entry: AuditTrailEntry) -> None:
    if conn is not None:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                action TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                details TEXT
            )
        ''')
        cursor.execute(
            'INSERT INTO audit_trail (action, timestamp, details) VALUES (?, ?, ?)',
            (entry.action, entry.timestamp.isoformat(), entry.details)
        )
        conn.commit()

class AuditTrailManager:
    def __init__(self, db_path: Optional[str] = None):
        self.entries: List[AuditTrailEntry] = []
        self.conn: Optional[sqlite3.Connection] = None
        if db_path:
            self.conn = sqlite3.connect(db_path)

    def add_entry(self, action: str, details: str) -> None:
        entry = AuditTrailEntry(action=action, timestamp=datetime.utcnow(), details=details)
        self.entries.append(entry)
        if self.conn:
            log_audit_entry(self.conn, entry)

    def close(self) -> None:
        if self.conn:
            self.conn.close()
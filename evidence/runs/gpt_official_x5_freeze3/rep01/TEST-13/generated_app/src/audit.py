from datetime import datetime
import sqlite3
from typing import Optional, List
from src.entities import AuditTrailEntry

class AuditTrailManager:
    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path
        self.entries: List[AuditTrailEntry] = []
        if db_path:
            self.conn = sqlite3.connect(db_path)
            self._init_db()
        else:
            self.conn = None

    def _init_db(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS audit_trail (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                action TEXT NOT NULL,
                details TEXT NOT NULL
            )
        ''')
        self.conn.commit()

    def log_audit_entry(self, action: str, details: str):
        entry = AuditTrailEntry(timestamp=datetime.utcnow(), action=action, details=details)
        self.entries.append(entry)
        if self.conn:
            cursor = self.conn.cursor()
            cursor.execute(
                'INSERT INTO audit_trail (timestamp, action, details) VALUES (?, ?, ?)',
                (entry.timestamp.isoformat(), entry.action, entry.details)
            )
            self.conn.commit()

    def get_all_entries(self) -> List[AuditTrailEntry]:
        if self.conn:
            cursor = self.conn.cursor()
            cursor.execute('SELECT timestamp, action, details FROM audit_trail ORDER BY id')
            rows = cursor.fetchall()
            return [AuditTrailEntry(datetime.fromisoformat(row[0]), row[1], row[2]) for row in rows]
        else:
            return self.entries

    def close(self):
        if self.conn:
            self.conn.close()

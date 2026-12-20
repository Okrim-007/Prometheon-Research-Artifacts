import datetime
import sqlite3
from src.entities import AuditTrailEntry


def log_audit_entry(action: str, details: str) -> AuditTrailEntry:
    return AuditTrailEntry(timestamp=datetime.datetime.utcnow(), action=action, details=details)

class AuditTrailStorage:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self._initialize_db()

    def _initialize_db(self):
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute('''
                CREATE TABLE IF NOT EXISTS audit_trail (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT NOT NULL,
                    action TEXT NOT NULL,
                    details TEXT NOT NULL
                )
            ''')
            conn.commit()

    def save_entry(self, entry: AuditTrailEntry) -> None:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute(
                'INSERT INTO audit_trail (timestamp, action, details) VALUES (?, ?, ?)',
                (entry.timestamp.isoformat(), entry.action, entry.details)
            )
            conn.commit()

    def load_all_entries(self) -> list[AuditTrailEntry]:
        with sqlite3.connect(self.db_path) as conn:
            c = conn.cursor()
            c.execute('SELECT timestamp, action, details FROM audit_trail ORDER BY timestamp')
            rows = c.fetchall()
            entries = []
            for ts, action, details in rows:
                entries.append(AuditTrailEntry(
                    timestamp=datetime.datetime.fromisoformat(ts),
                    action=action,
                    details=details
                ))
            return entries

import sqlite3
from datetime import datetime
from typing import List, Optional
from src.entities import AuditTrailEntry

DB_PATH = 'audit_trail.db'


def _init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS audit_trail (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            details TEXT
        )
    ''')
    conn.commit()
    conn.close()


def log_audit_entry(action: str, details: str, persist: bool = True) -> AuditTrailEntry:
    entry = AuditTrailEntry(action=action, timestamp=datetime.utcnow(), details=details)
    if persist:
        _init_db()
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute('INSERT INTO audit_trail (action, timestamp, details) VALUES (?, ?, ?)',
                  (entry.action, entry.timestamp.isoformat(), entry.details))
        conn.commit()
        conn.close()
    return entry


def get_audit_trail() -> List[AuditTrailEntry]:
    _init_db()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT action, timestamp, details FROM audit_trail ORDER BY id ASC')
    rows = c.fetchall()
    conn.close()
    entries = []
    for action, timestamp_str, details in rows:
        try:
            timestamp = datetime.fromisoformat(timestamp_str)
        except Exception:
            timestamp = datetime.utcnow()
        entries.append(AuditTrailEntry(action=action, timestamp=timestamp, details=details))
    return entries

import sqlite3
from contextlib import contextmanager

class Database:
    def __init__(self, db_path='app.db'):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path, detect_types=sqlite3.PARSE_DECLTYPES)
        self.conn.row_factory = sqlite3.Row
        self._initialize()

    def _initialize(self):
        c = self.conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS documents (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                path TEXT UNIQUE NOT NULL,
                content TEXT NOT NULL,
                last_modified TIMESTAMP NOT NULL
            )
        ''')
        c.execute('''
            CREATE TABLE IF NOT EXISTS indexes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                document_id INTEGER NOT NULL,
                term TEXT NOT NULL,
                frequency INTEGER NOT NULL,
                last_updated TIMESTAMP NOT NULL,
                UNIQUE(document_id, term),
                FOREIGN KEY(document_id) REFERENCES documents(id) ON DELETE CASCADE
            )
        ''')
        self.conn.commit()

    @contextmanager
    def cursor(self):
        c = self.conn.cursor()
        try:
            yield c
            self.conn.commit()
        except Exception:
            self.conn.rollback()
            raise
        finally:
            c.close()

    def close(self):
        self.conn.close()

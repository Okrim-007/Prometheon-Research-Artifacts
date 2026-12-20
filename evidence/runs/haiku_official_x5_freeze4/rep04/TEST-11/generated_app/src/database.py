import sqlite3
import datetime
import uuid
import os
from pathlib import Path

class Database:
    def __init__(self, db_path=None):
        if db_path is None:
            app_data = Path.home() / 'AppData' / 'Local' / 'FileEncryptor'
            app_data.mkdir(parents=True, exist_ok=True)
            db_path = app_data / 'encryption.db'
        self.db_path = db_path
        self.conn = None
        self.init_db()

    def init_db(self):
        self.conn = sqlite3.connect(str(self.db_path))
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS EncryptionKey (
                id TEXT PRIMARY KEY,
                salt BLOB NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS EncryptedFile (
                id TEXT PRIMARY KEY,
                original_filename TEXT NOT NULL,
                iv BLOB NOT NULL,
                tag BLOB NOT NULL,
                encrypted_data BLOB NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS DecryptionLog (
                id TEXT PRIMARY KEY,
                file_id TEXT NOT NULL,
                decrypted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (file_id) REFERENCES EncryptedFile(id)
            )
        ''')
        self.conn.commit()

    def store_encryption_key(self, salt):
        key_id = str(uuid.uuid4())
        cursor = self.conn.cursor()
        cursor.execute('INSERT INTO EncryptionKey (id, salt) VALUES (?, ?)', (key_id, salt))
        self.conn.commit()
        return key_id

    def retrieve_encryption_key(self, key_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT salt FROM EncryptionKey WHERE id = ?', (key_id,))
        result = cursor.fetchone()
        return result[0] if result else None

    def store_encrypted_file(self, original_filename, iv, tag, encrypted_data):
        file_id = str(uuid.uuid4())
        cursor = self.conn.cursor()
        cursor.execute(
            'INSERT INTO EncryptedFile (id, original_filename, iv, tag, encrypted_data) VALUES (?, ?, ?, ?, ?)',
            (file_id, original_filename, iv, tag, encrypted_data)
        )
        self.conn.commit()
        return file_id

    def retrieve_encrypted_file(self, file_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT original_filename, iv, tag, encrypted_data FROM EncryptedFile WHERE id = ?', (file_id,))
        result = cursor.fetchone()
        return result if result else None

    def log_decryption_event(self, file_id):
        log_id = str(uuid.uuid4())
        cursor = self.conn.cursor()
        cursor.execute('INSERT INTO DecryptionLog (id, file_id) VALUES (?, ?)', (log_id, file_id))
        self.conn.commit()

    def close(self):
        if self.conn:
            self.conn.close()

def init_database(db_path=None):
    return Database(db_path)

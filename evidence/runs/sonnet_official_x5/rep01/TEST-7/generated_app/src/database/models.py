import json
from datetime import datetime

class ApiConfiguration:
    def __init__(self, db_manager):
        self.db_manager = db_manager
    
    def save(self, url, method, headers=None, body=None):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        headers_json = json.dumps(headers) if headers else None
        created_at = datetime.utcnow().isoformat()
        
        cursor.execute('''
            INSERT INTO api_configuration (url, method, headers, body, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (url, method, headers_json, body, created_at))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_latest(self):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, url, method, headers, body, created_at
            FROM api_configuration
            ORDER BY id DESC
            LIMIT 1
        ''')
        
        row = cursor.fetchone()
        if row:
            return {
                'id': row['id'],
                'url': row['url'],
                'method': row['method'],
                'headers': json.loads(row['headers']) if row['headers'] else {},
                'body': row['body'],
                'created_at': row['created_at']
            }
        return None

class FetchHistory:
    def __init__(self, db_manager):
        self.db_manager = db_manager
    
    def save(self, config_id, status_code=None, response_data=None, error_message=None):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        timestamp = datetime.utcnow().isoformat()
        
        cursor.execute('''
            INSERT INTO fetch_history (config_id, timestamp, status_code, response_data, error_message)
            VALUES (?, ?, ?, ?, ?)
        ''', (config_id, timestamp, status_code, response_data, error_message))
        
        conn.commit()
        return cursor.lastrowid
    
    def get_all(self):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT h.id, h.config_id, h.timestamp, h.status_code, h.response_data, h.error_message,
                   c.url, c.method
            FROM fetch_history h
            JOIN api_configuration c ON h.config_id = c.id
            ORDER BY h.timestamp DESC
        ''')
        
        rows = cursor.fetchall()
        return [{
            'id': row['id'],
            'config_id': row['config_id'],
            'timestamp': row['timestamp'],
            'status_code': row['status_code'],
            'response_data': row['response_data'],
            'error_message': row['error_message'],
            'url': row['url'],
            'method': row['method']
        } for row in rows]
    
    def get_by_id(self, history_id):
        conn = self.db_manager.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT h.id, h.config_id, h.timestamp, h.status_code, h.response_data, h.error_message,
                   c.url, c.method, c.headers, c.body
            FROM fetch_history h
            JOIN api_configuration c ON h.config_id = c.id
            WHERE h.id = ?
        ''', (history_id,))
        
        row = cursor.fetchone()
        if row:
            return {
                'id': row['id'],
                'config_id': row['config_id'],
                'timestamp': row['timestamp'],
                'status_code': row['status_code'],
                'response_data': row['response_data'],
                'error_message': row['error_message'],
                'url': row['url'],
                'method': row['method'],
                'headers': json.loads(row['headers']) if row['headers'] else {},
                'body': row['body']
            }
        return None

from src.database import get_connection, close_connection

def store_query_result(query_text, answer, source_doc_ids):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO query_results (query_text, answer) VALUES (?, ?)',
        (query_text, answer)
    )
    result_id = cursor.lastrowid
    
    for doc_id in source_doc_ids:
        cursor.execute(
            'INSERT INTO query_sources (query_result_id, document_id) VALUES (?, ?)',
            (result_id, doc_id)
        )
    
    conn.commit()
    close_connection(conn)
    return result_id

def get_query_history():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, query_text, created_at FROM query_results ORDER BY created_at DESC LIMIT 20')
    results = cursor.fetchall()
    close_connection(conn)
    return results

def get_query_by_id(query_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute('SELECT id, query_text, answer, created_at FROM query_results WHERE id = ?', (query_id,))
    result = cursor.fetchone()
    
    if result:
        cursor.execute('SELECT document_id FROM query_sources WHERE query_result_id = ?', (query_id,))
        sources = cursor.fetchall()
        close_connection(conn)
        return result, [s[0] for s in sources]
    
    close_connection(conn)
    return None, []

import sqlite3
import json
from pathlib import Path




DB_FILE = Path(__file__).parent.parent / 'upqc.db'

def _get_conn():
    DB_FILE.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_FILE)
    return conn


def init_db():
    conn = _get_conn()
    cur = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS searches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT,
            result_json TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()


def save_search_result(query, results):
    try:
        conn = _get_conn()
        cur = conn.cursor()
        cur.execute('INSERT INTO searches (query, result_json) VALUES (?, ?)', (query, json.dumps(results)))
        conn.commit()
    finally:
        conn.close()


# initialize DB on import
init_db()

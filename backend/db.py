import sqlite3
import os

DB = os.environ.get('AI4REACH_DB', 'ai4reach.db')

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS interactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_identifier TEXT,
            original TEXT,
            simplified TEXT,
            channel TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def save_interaction(user_identifier, original, simplified, channel='api'):
    try:
        conn = sqlite3.connect(DB)
        c = conn.cursor()
        c.execute('INSERT INTO interactions (user_identifier, original, simplified, channel) VALUES (?,?,?,?)',
                  (user_identifier, original, simplified, channel))
        conn.commit()
        conn.close()
    except Exception as e:
        print('DB save failed:', e)

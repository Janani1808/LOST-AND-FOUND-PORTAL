
import sqlite3

DB_PATH = 'lost_and_found.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_all_items():
    conn = get_db_connection()
    items = conn.execute('SELECT * FROM items').fetchall()
    conn.close()
    return [dict(item) for item in items]

def add_item(item):
    conn = get_db_connection()
    conn.execute('''
        INSERT INTO items (type, category, description, location, date, image_path, user_email)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (
        item['type'], item['category'], item['description'], item['location'],
        item['date'], item.get('image_path', ''), item.get('user_email', '')
    ))
    conn.commit()
    conn.close()

# multiparser/models.py

import sqlite3

def create_connection():
    conn = sqlite3.connect("scrapy_data.db")
    return conn

def create_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS parsed_data (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT,
            title TEXT
        )
    ''')
    conn.commit()
    conn.close()
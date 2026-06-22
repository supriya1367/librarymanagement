import shutil
import os

# Define project name
project_name = 'LibraryInventorySystem'
os.makedirs(project_name, exist_ok=True)

# Re-write the database_manager.py file
db_manager_code = """import sqlite3
import pandas as pd

class LibraryDB:
    def __init__(self, db_name='library.db'):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        cursor = self.conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                author TEXT NOT NULL,
                isbn TEXT UNIQUE,
                quantity INTEGER DEFAULT 1
            )
        ''')
        self.conn.commit()

    def add_book(self, title, author, isbn, quantity):
        try:
            cursor = self.conn.cursor()
            cursor.execute('INSERT INTO books (title, author, isbn, quantity) VALUES (?, ?, ?, ?)', 
                           (title, author, isbn, quantity))
            self.conn.commit()
            return True
        except sqlite3.IntegrityError:
            return False

    def delete_book(self, isbn):
        cursor = self.conn.cursor()
        cursor.execute('DELETE FROM books WHERE isbn = ?', (isbn,))
        self.conn.commit()
        return cursor.rowcount > 0

    def get_all_books(self):
        return pd.read_sql_query('SELECT * FROM books', self.conn)

    def search_books(self, query):
        sql = 'SELECT * FROM books WHERE title LIKE ?'
        return pd.read_sql_query(sql, self.conn, params=(f'%{query}%',))

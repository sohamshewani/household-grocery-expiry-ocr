# database.py
import sqlite3
class Database:
    def __init__(self):
        self.conn = sqlite3.connect('data.db')
        self.cursor = self.conn.cursor()
        self.create_tables()
    def create_tables(self):
        self.cursor.execute('CREATE TABLE IF NOT EXISTS products (hash TEXT PRIMARY KEY, expiration_date TEXT)')
        self.cursor.execute('CREATE TABLE IF NOT EXISTS historical_data (product TEXT, date TEXT)')
        self.conn.commit()
    def add_product(self, product_hash):
        self.cursor.execute('INSERT INTO products (hash) VALUES (?)', (product_hash,))
        self.conn.commit()
    def get_products(self, product_hashes):
        self.cursor.execute('SELECT hash FROM products WHERE hash IN ({})'.format(','.join('?' * len(product_hashes))), product_hashes)
        return [row[0] for row in self.cursor.fetchall()]
    def get_expiration_date(self, product_hash):
        self.cursor.execute('SELECT expiration_date FROM products WHERE hash = ?', (product_hash,))
        row = self.cursor.fetchone()
        return row[0] if row else None
    def expire_product(self, product_hash):
        self.cursor.execute('DELETE FROM products WHERE hash = ?', (product_hash,))
        self.conn.commit()
    def get_historical_data(self):
        self.cursor.execute('SELECT product, date FROM historical_data')
        return [(row[0], row[1]) for row in self.cursor.fetchall()]
    def close(self):
        self.conn.close()
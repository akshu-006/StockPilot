
import sqlite3
from pathlib import Path

DB_NAME = Path(__file__).with_name("stockpilot.db")


def connect():
    return sqlite3.connect(DB_NAME)


def create_table():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            product_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT NOT NULL,
            quantity INTEGER NOT NULL,
            price REAL NOT NULL,
            low_stock_limit INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_product(name, category, quantity, price, low_stock_limit):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO products (name, category, quantity, price, low_stock_limit)
        VALUES (?, ?, ?, ?, ?)
    """, (name, category, quantity, price, low_stock_limit))

    conn.commit()
    conn.close()


def view_products():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT product_id, name, category, quantity, price, low_stock_limit
        FROM products
        ORDER BY product_id
    """)

    products = cursor.fetchall()
    conn.close()

    return products


def update_product(product_id, name, category, quantity, price, low_stock_limit):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products
        SET name = ?, category = ?, quantity = ?, price = ?, low_stock_limit = ?
        WHERE product_id = ?
    """, (name, category, quantity, price, low_stock_limit, product_id))

    updated = cursor.rowcount

    conn.commit()
    conn.close()

    return updated


def delete_product(product_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM products WHERE product_id = ?
    """, (product_id,))

    deleted = cursor.rowcount

    conn.commit()
    conn.close()

    return deleted


create_table()


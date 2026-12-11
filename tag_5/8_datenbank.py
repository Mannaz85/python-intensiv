"""
Arbeiten mit sqlite3 (Datenbank)

Relationale Datenbanken (Tabellen, die verknüpft werden)
"""

import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).parent
DATABASE_FILE: str = "products.db"


def create_product(connection: sqlite3.Connection, name: str, price: float, stock: int):
    """Trage ein Produkt in die products Tabelle ein."""
    cursor = connection.cursor()
    sql = """
        INSERT INTO products (
            name,
            price,
            stock
        )
        VALUES (?, ?, ?)
        """

    cursor.execute(sql, (name, price, stock))
    connection.commit()


def create_product_table(connection: sqlite3.Connection):
    """Erstelle eine Tabelle products wenn sie nicht existiert."""

    cursor = connection.cursor()
    sql = """
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            price REAL NOT NULL,
            stock INTEGER NOT NULL
        )
        """
    cursor.execute(sql)
    connection.commit()


def get_products(connection: sqlite3.Connection) -> list:
    """Selektiere alle Produkte aus der products Tabelle."""
    cursor = connection.cursor()
    sql = """
        SELECT
            id,
            name,
            price,
            stock
        FROM products
        """
    cursor.execute(sql)
    return cursor.fetchall()


with sqlite3.connect(BASE_DIR / DATABASE_FILE) as connection:
    create_product_table(connection)
    create_product(connection, "Computermaus", 23.2, 4)
    result = get_products(connection)
    print(result)

    products = [
        ["PC", 333.33, 3],
        ["Telefon", 343.3, 4],
        ["Auto", 343.2, 8],
    ]
    for product in products:
        # das *product bedeutet => Entpacke die Liste product in 3 Argumente
        create_product(connection, *product)

    # Übergabe der Argumente
    for name, price, stock in products:
        create_product(connection, name, price, stock)


# Aus Datenbank in pandas dataframe lesen
import pandas as pd

with sqlite3.connect(BASE_DIR / DATABASE_FILE) as connection:
    df = pd.read_sql_query("select * from products", connection)
    print(df)

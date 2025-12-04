import sqlite3

def get_conn():
    return sqlite3.connect("expenses.db")

def setup_db():
    conn = get_conn()
    c = conn.cursor()

    # Table for storing expenses
    c.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL,
            category TEXT,
            date TEXT
        )
    """)

    # Table for storing budgets
    c.execute("""
        CREATE TABLE IF NOT EXISTS budgets (
            category TEXT PRIMARY KEY,
            budget REAL
        )
    """)

    conn.commit()
    conn.close()

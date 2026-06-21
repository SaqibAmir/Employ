import sqlite3



def connect():
    return sqlite3.connect("employees.db")


def create_tables():
    db = connect()
    cursor = db.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees(id INTEGER PRIMARY KEY AUTOINCREMENT,name TEXT,age INTEGER,department TEXT,salary REAL,position TEXT)""")

    db.commit()
    db.close()
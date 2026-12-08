import sqlite3

# Establish database connection
def create_db_connection():
    conn = sqlite3.connect("students.db")
    return conn


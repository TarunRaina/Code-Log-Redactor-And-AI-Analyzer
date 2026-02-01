import sqlite3
import os

DB_FILE = "files.db"

def get_connection():
    conn = sqlite3.connect(DB_FILE)
    return conn

def initialize_db():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            sha256 TEXT UNIQUE,
            redacted_filename TEXT
        )
    """)
    conn.commit()
    conn.close()

def check_file_exists(file_hash):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT redacted_filename FROM files WHERE sha256=?", (file_hash,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else None

def insert_file(filename, file_hash, redacted_filename):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO files (filename, sha256, redacted_filename) VALUES (?, ?, ?)",
        (filename, file_hash, redacted_filename)
    )
    conn.commit()
    conn.close()

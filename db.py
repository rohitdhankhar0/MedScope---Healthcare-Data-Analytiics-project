import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "healthcare.db")

conn = sqlite3.connect(db_path, check_same_thread=False)
cursor = conn.cursor()

# Hospitals
cursor.execute("""
CREATE TABLE IF NOT EXISTS hospitals(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    hospital_code TEXT UNIQUE
)
""")

# Users
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    username TEXT PRIMARY KEY,
    password BLOB,
    role TEXT,
    hospital_id INTEGER
)
""")

# Patient Data (UPDATED)
cursor.execute("""
CREATE TABLE IF NOT EXISTS patient_data(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hospital_id INTEGER,
    date TEXT,
    disease TEXT,
    city TEXT,
    cases INTEGER,
    death INTEGER,
    recovered INTEGER,
    active INTEGER
)
""")

conn.commit()
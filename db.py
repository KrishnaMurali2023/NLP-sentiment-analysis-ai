import sqlite3
from datetime import datetime

conn = sqlite3.connect("sentiment_logs.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS predictions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT,
    model_used TEXT,
    sentiment TEXT,
    confidence REAL,
    timestamp TEXT
)
""")

conn.commit()
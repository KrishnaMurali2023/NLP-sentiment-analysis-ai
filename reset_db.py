import sqlite3

conn = sqlite3.connect("sentiment_logs.db")
cursor = conn.cursor()

# Clear all rows
cursor.execute("DELETE FROM predictions")

# Reset auto-increment counter
cursor.execute("DELETE FROM sqlite_sequence WHERE name='predictions'")

conn.commit()

print("✅ All prediction data cleared and ID counter reset!")

conn.close()
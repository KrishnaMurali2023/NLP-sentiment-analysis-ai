import sqlite3

conn = sqlite3.connect("sentiment_logs.db")
cursor = conn.cursor()

# show all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print("Tables:", cursor.fetchall())

# FIXED TABLE NAME
table_name = "predictions"

cursor.execute(f"SELECT * FROM {table_name}")
rows = cursor.fetchall()

print("\n--- DATA ---")
for row in rows:
    print(row)

conn.close()
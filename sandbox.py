import sqlite3
print("Sandbox environment initialized.")
conn = sqlite3.connect("database_file.db")

conn.close()

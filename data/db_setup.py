import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import sqlite3
from data.rag_data import documents
from config import DB_PATH

conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS documents (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    text TEXT
)
""")

cursor.execute("DELETE FROM documents")

for doc in documents:
    cursor.execute("INSERT INTO documents (text) VALUES (?)", (doc,))

conn.commit()
conn.close()

print("Database setup complete ")
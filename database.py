import sqlite3

conn = sqlite3.connect("healthcare.db")
c = conn.cursor()

# Users table
c.execute("""
CREATE TABLE users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT,
password TEXT
)
""")

# Admin table
c.execute("""
CREATE TABLE admin(
username TEXT,
password TEXT
)
""")

# Appointment table
c.execute("""
CREATE TABLE appointments(
id INTEGER PRIMARY KEY AUTOINCREMENT,
patient TEXT,
doctor TEXT,
date TEXT
)
""")

# Insert default admin
c.execute("INSERT INTO admin VALUES('admin','admin123')")

conn.commit()
conn.close()
print("Database Created Successfully")

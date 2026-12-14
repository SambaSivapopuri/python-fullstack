"""Day 17: basic to advanced. Run: python levels.py"""
import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE u (id INTEGER PRIMARY KEY, name TEXT UNIQUE)")

# Basic: parameterized insert
db.execute("INSERT INTO u (name) VALUES (?)", ("Asha",))
db.commit()

# Intermediate: transaction that rolls back
try:
    with db:
        db.execute("INSERT INTO u (name) VALUES ('Ravi')")
        db.execute("INSERT INTO u (name) VALUES ('Asha')")   # duplicate
except sqlite3.IntegrityError:
    print("Rolled back:", db.execute("SELECT name FROM u").fetchall())

# Advanced: see SQL injection, then stop it
attack = "' OR '1'='1"
print("Unsafe:", db.execute(f"SELECT * FROM u WHERE name = '{attack}'").fetchall())
print("Safe  :", db.execute("SELECT * FROM u WHERE name = ?", (attack,)).fetchall())

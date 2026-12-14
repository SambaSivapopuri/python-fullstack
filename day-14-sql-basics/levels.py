"""Day 14: basic to advanced. Run: python levels.py"""
import sqlite3
db = sqlite3.connect(":memory:")

# Basic: create, insert, select
db.execute("CREATE TABLE item (id INTEGER PRIMARY KEY, name TEXT NOT NULL, price REAL CHECK (price > 0))")
db.executemany("INSERT INTO item (name, price) VALUES (?, ?)", [("Pen", 10), ("Book", 120), ("Bag", 700)])
print(db.execute("SELECT * FROM item").fetchall())

# Intermediate: filter, sort, limit, update
db.execute("UPDATE item SET price = price + 5 WHERE name = 'Pen'")
print(db.execute("SELECT name FROM item WHERE price BETWEEN 10 AND 200 ORDER BY price DESC LIMIT 2").fetchall())

# Advanced: CASE and upsert
db.execute("INSERT INTO item (id, name, price) VALUES (1, 'Pen', 20) ON CONFLICT(id) DO UPDATE SET price = excluded.price")
print(db.execute("SELECT name, CASE WHEN price > 100 THEN 'costly' ELSE 'cheap' END FROM item").fetchall())

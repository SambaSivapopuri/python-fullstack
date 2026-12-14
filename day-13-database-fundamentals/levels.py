"""Day 13: basic to advanced. Run: python levels.py"""
import sqlite3
db = sqlite3.connect(":memory:")

# Basic: one table with a primary key
db.execute("CREATE TABLE author (id INTEGER PRIMARY KEY, name TEXT)")
db.execute("INSERT INTO author (name) VALUES ('Kalki')")

# Intermediate: one-to-many with a foreign key
db.execute("PRAGMA foreign_keys = ON")
db.execute("CREATE TABLE book (id INTEGER PRIMARY KEY, title TEXT, author_id INTEGER REFERENCES author(id))")
db.execute("INSERT INTO book (title, author_id) VALUES ('Ponniyin Selvan', 1)")
try:
    db.execute("INSERT INTO book (title, author_id) VALUES ('Ghost', 99)")
except sqlite3.IntegrityError as error:
    print("Blocked:", error)

# Advanced: index, to search faster
db.execute("CREATE INDEX idx_book_author ON book(author_id)")
for row in db.execute("EXPLAIN QUERY PLAN SELECT * FROM book WHERE author_id = 1"):
    print(row[-1])

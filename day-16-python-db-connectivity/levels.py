"""Day 16: basic to advanced. Run: python levels.py"""
import sqlite3
from contextlib import closing

# Basic: connect, execute, fetch
with closing(sqlite3.connect(":memory:")) as db:
    print(db.execute("SELECT sqlite_version()").fetchone()[0])

    # Intermediate: named columns and many inserts
    db.row_factory = sqlite3.Row
    db.execute("CREATE TABLE s (name TEXT, marks INTEGER)")
    db.executemany("INSERT INTO s VALUES (:name, :marks)", [{"name": "A", "marks": 80}])
    db.commit()
    print(dict(db.execute("SELECT * FROM s").fetchone()))

    # Advanced: call a Python function from SQL
    db.create_function("grade", 1, lambda m: "Pass" if m >= 40 else "Fail")
    print(db.execute("SELECT grade(marks) FROM s").fetchone()[0])

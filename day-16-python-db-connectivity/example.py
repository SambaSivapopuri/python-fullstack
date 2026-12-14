import sqlite3
from contextlib import closing
from pathlib import Path

database = Path(__file__).parent / "school.db"

with closing(sqlite3.connect(database)) as connection:
    connection.row_factory = sqlite3.Row
    connection.execute(
        "CREATE TABLE IF NOT EXISTS students (id INTEGER PRIMARY KEY, name TEXT)"
    )
    connection.execute("INSERT INTO students (name) VALUES (?)", ("Asha",))
    connection.commit()

    for row in connection.execute("SELECT * FROM students"):
        print(row["id"], row["name"])

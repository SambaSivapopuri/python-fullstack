"""Runs queries.sql against a temporary in-memory database."""
import sqlite3
from pathlib import Path

script = (Path(__file__).parent / "queries.sql").read_text(encoding="utf-8")
connection = sqlite3.connect(":memory:")

statement = ""
for line in script.splitlines(keepends=True):
    statement += line
    if sqlite3.complete_statement(statement):
        cursor = connection.execute(statement)
        if cursor.description:      # only SELECT returns columns
            print([column[0] for column in cursor.description])
            for row in cursor:
                print(row)
            print()
        statement = ""
connection.close()

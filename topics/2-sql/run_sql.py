"""Run a lesson:  python run_sql.py 02_select_filter.sql"""
import sqlite3
import sys
from pathlib import Path


def run(db, path, show):
    statement = ""
    for line in path.read_text(encoding="utf-8").splitlines(keepends=True):
        if not statement and (line.startswith("--") or not line.strip()):
            if show and line.strip():
                print(line.rstrip())
            continue
        statement += line
        if sqlite3.complete_statement(statement):
            cursor = db.execute(statement)
            if show:
                print(">", " ".join(statement.split()))
                if cursor.description:
                    print("  ", [column[0] for column in cursor.description])
                    for row in cursor:
                        print("  ", row)
            statement = ""


here = Path(__file__).parent
if len(sys.argv) != 2:
    sys.exit(__doc__)
connection = sqlite3.connect(":memory:", isolation_level=None)
run(connection, here / "00_setup.sql", show=False)
run(connection, here / sys.argv[1], show=True)

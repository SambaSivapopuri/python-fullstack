# Day 16: Connecting Python to a Database

## Explanation
Five steps, always:

1. **Connect** to the database.
2. Get a **cursor** (or call `execute` on the connection).
3. **Execute** SQL.
4. **Commit** if you changed data.
5. **Close** the connection.

We use `sqlite3`, built into Python. MySQL and PostgreSQL follow the same pattern with other libraries (`mysql-connector-python`, `psycopg`).

`row_factory = sqlite3.Row` lets you read columns by name.

## Common mistake
Forgetting `commit()`: the data disappears when the connection closes.

## Practice
1. Read a name and marks with `input()` and save them.
2. Print all records as a neat table.

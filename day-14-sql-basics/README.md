# Day 14: SQL Basics: DDL, DML, Constraints, Queries

## Explanation
**SQL** is the language for talking to a database.

| Group | Purpose | Commands |
|---|---|---|
| DDL | define structure | `CREATE`, `ALTER`, `DROP` |
| DML | change data | `INSERT`, `UPDATE`, `DELETE` |
| Query | read data | `SELECT` |

**Constraints** protect data: `PRIMARY KEY`, `NOT NULL`, `UNIQUE`, `CHECK`, `DEFAULT`, `FOREIGN KEY`.

## Run
No installation is needed, because SQLite comes with Python:
```
python run_sql.py
```

## Common mistake
`UPDATE` or `DELETE` without `WHERE` changes **every row**.

## Practice
1. Add a `city` column using `ALTER TABLE`.
2. Show students with marks between 60 and 80.
3. Show names starting with "A" (`LIKE 'A%'`).

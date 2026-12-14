# Day 17: CRUD, Transactions and Parameterized Queries

## CRUD
| Letter | Action | SQL |
|---|---|---|
| C | Create | `INSERT` |
| R | Read | `SELECT` |
| U | Update | `UPDATE` |
| D | Delete | `DELETE` |

## Transaction
A group of steps that must **all succeed or all fail**. In a money transfer, debit and credit go together.
`with connection:` commits on success and rolls back on error.

## Parameterized queries (very important)
```python
# DANGEROUS: the user's text becomes part of the SQL (SQL injection)
connection.execute(f"SELECT * FROM users WHERE name = '{name}'")
# SAFE
connection.execute("SELECT * FROM users WHERE name = ?", (name,))
```

## Practice
1. Turn `example.py` into a menu driven program.
2. Explain what happens if someone types `' OR '1'='1` into the unsafe query.

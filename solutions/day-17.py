"""Day 17 answers."""
import sqlite3

def find(db, name):
    """Basic: return rows with this name using a ? placeholder."""
    return db.execute("SELECT name, balance FROM acc WHERE name = ?", (name,)).fetchall()

def delete(db, name):
    """Intermediate: delete the account, commit, and return how many rows were removed."""
    with db:
        return db.execute("DELETE FROM acc WHERE name = ?", (name,)).rowcount

def transfer(db, source, target, amount):
    """Advanced: move money in one transaction. Return False (and change nothing) if funds are short."""
    try:
        with db:
            db.execute("UPDATE acc SET balance = balance + ? WHERE name = ?", (amount, target))
            db.execute("UPDATE acc SET balance = balance - ? WHERE name = ?", (amount, source))
        return True
    except sqlite3.IntegrityError:
        return False

def setup():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE acc (name TEXT, balance INTEGER CHECK (balance >= 0))")
    db.executemany("INSERT INTO acc VALUES (?, ?)", [("A", 100), ("B", 0)])
    db.commit()
    return db

def _transfer():
    db = setup()
    return transfer(db, "A", "B", 40) and not transfer(db, "A", "B", 500) and find(db, "B") == [("B", 40)]


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("find", lambda: find(setup(), "A") == [("A", 100)] and find(setup(), "' OR '1'='1") == [])
check("delete", lambda: delete(setup(), "A") == 1)
check("transfer", _transfer)

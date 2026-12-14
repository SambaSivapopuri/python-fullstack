"""Day 14 practice. Write the code, then run: python practice.py
Every line should say PASS."""
import sqlite3

def all_names():
    """Basic: query every name from item."""
    raise NotImplementedError("write your code here")

def costly_items():
    """Intermediate: names with price over 100, highest price first."""
    raise NotImplementedError("write your code here")

def price_bands():
    """Advanced: name and 'high' (price > 100) or 'low', ordered by name."""
    raise NotImplementedError("write your code here")

def rows(sql):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE item (name TEXT, price REAL)")
    db.executemany("INSERT INTO item VALUES (?, ?)", [("Pen", 10), ("Book", 120), ("Bag", 700)])
    return db.execute(sql).fetchall()


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("all_names", lambda: sorted(rows(all_names())) == [("Bag",), ("Book",), ("Pen",)])
check("costly_items", lambda: rows(costly_items()) == [("Bag",), ("Book",)])
check("price_bands", lambda: rows(price_bands()) == [("Bag", "high"), ("Book", "high"), ("Pen", "low")])

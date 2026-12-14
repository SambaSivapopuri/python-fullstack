"""Day 14 answers."""
import sqlite3

def all_names():
    """Basic: query every name from item."""
    return "SELECT name FROM item"

def costly_items():
    """Intermediate: names with price over 100, highest price first."""
    return "SELECT name FROM item WHERE price > 100 ORDER BY price DESC"

def price_bands():
    """Advanced: name and 'high' (price > 100) or 'low', ordered by name."""
    return "SELECT name, CASE WHEN price > 100 THEN 'high' ELSE 'low' END FROM item ORDER BY name"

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

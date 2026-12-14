import sqlite3

db = sqlite3.connect(":memory:")
db.execute(
    "CREATE TABLE accounts (id INTEGER PRIMARY KEY, name TEXT, "
    "balance INTEGER CHECK (balance >= 0))"
)


def create(name, balance):
    with db:
        return db.execute(
            "INSERT INTO accounts (name, balance) VALUES (?, ?)", (name, balance)
        ).lastrowid


def read_all():
    return db.execute("SELECT * FROM accounts").fetchall()


def rename(account_id, name):
    with db:
        db.execute("UPDATE accounts SET name = ? WHERE id = ?", (name, account_id))


def delete(account_id):
    with db:
        db.execute("DELETE FROM accounts WHERE id = ?", (account_id,))


def transfer(source, target, amount):
    sql = "UPDATE accounts SET balance = balance + ? WHERE id = ?"
    try:
        with db:                      # one transaction
            db.execute(sql, (amount, target))
            db.execute(sql, (-amount, source))
        print("Transfer done")
    except sqlite3.IntegrityError:
        print("Transfer failed, nothing changed")


a = create("Asha", 1000)
b = create("Ravi", 500)
transfer(a, b, 300)
transfer(a, b, 5000)
print(read_all())
rename(b, "Ravi Kumar")
delete(a)
print(read_all())
db.close()

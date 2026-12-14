"""Day 27 answers."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)

def add_book(title, price):
    """Basic: save a book and return its id."""
    book = Book(title=title, price=price)
    db.session.add(book)
    db.session.commit()
    return book.id

def cheap_titles(limit):
    """Intermediate: titles priced below limit, A to Z."""
    return list(db.session.scalars(db.select(Book.title).where(Book.price < limit).order_by(Book.title)))

def total_value():
    """Advanced: sum of all prices using db.func (0 when empty)."""
    return db.session.scalar(db.select(db.func.coalesce(db.func.sum(Book.price), 0)))

def with_db(action):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    db.init_app(app)
    with app.app_context():
        db.create_all()
        return action()

def _cheap():
    add_book("Z", 10), add_book("A", 20), add_book("M", 900)
    return cheap_titles(100) == ["A", "Z"]


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("add_book", lambda: with_db(lambda: add_book("A", 1) == 1))
check("cheap_titles", lambda: with_db(_cheap))
check("total_value", lambda: with_db(lambda: total_value() == 0 and bool(add_book("A", 5)) and total_value() == 5))

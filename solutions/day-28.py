"""Day 28 answers."""
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Author(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True)
    books = db.relationship("Book", backref="author", cascade="all, delete-orphan")

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50))
    author_id = db.Column(db.ForeignKey("author.id"), nullable=False)

def create_author(name, titles):
    """Basic: save an author together with their books."""
    db.session.add(Author(name=name, books=[Book(title=t) for t in titles]))
    db.session.commit()

def author_of(title):
    """Intermediate: return the author's name for a book title."""
    return db.session.scalar(db.select(Book).filter_by(title=title)).author.name

def delete_author(name):
    """Advanced: delete the author (the books go too) and return how many books remain."""
    db.session.delete(db.session.scalar(db.select(Author).filter_by(name=name)))
    db.session.commit()
    return db.session.scalar(db.select(db.func.count(Book.id)))

def with_db(action):
    app = Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///:memory:"
    db.init_app(app)
    with app.app_context():
        db.create_all()
        create_author("A", ["x", "y"])
        create_author("B", ["z"])
        return action()


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("create_author", lambda: with_db(lambda: db.session.scalar(db.select(db.func.count(Book.id))) == 3))
check("author_of", lambda: with_db(lambda: author_of("z") == "B"))
check("delete_author", lambda: with_db(lambda: delete_author("A") == 1))

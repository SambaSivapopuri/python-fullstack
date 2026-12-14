"""Day 24 answers."""
from flask import Flask, request

BOOKS = [{"id": 1, "title": "Python", "author": "A"}, {"id": 2, "title": "SQL", "author": "B"}]

def add_list(app, books):
    """Basic: GET /books returns the list."""
    app.add_url_rule("/books", "list", lambda: books)

def add_search(app, books):
    """Intermediate: GET /search?author=A returns only that author's books."""
    app.add_url_rule("/search", "search",
                     lambda: [b for b in books if b["author"] == request.args.get("author")])

def add_create(app, books):
    """Advanced: POST /books needs title and author (else 400); add with the next id and return 201."""
    @app.post("/books")
    def create():
        data = request.get_json(silent=True) or {}
        if not data.get("title") or not data.get("author"):
            return {"error": "title and author required"}, 400
        book = {"id": len(books) + 1, "title": data["title"], "author": data["author"]}
        books.append(book)
        return book, 201

def client(setup):
    app = Flask(__name__)
    setup(app, [dict(b) for b in BOOKS])
    return app.test_client()


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("add_list", lambda: len(client(add_list).get("/books").get_json()) == 2)
check("add_search", lambda: client(add_search).get("/search?author=B").get_json()[0]["title"] == "SQL")
check("add_create", lambda: client(add_create).post("/books", json={"title": "R", "author": "C"}).get_json()["id"] == 3 and client(add_create).post("/books", json={}).status_code == 400)

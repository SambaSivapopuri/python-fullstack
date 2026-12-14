"""LEVEL: Beginner to Intermediate. A full CRUD API.  --serve to run it."""
import sys

from flask import Flask, abort, request

app = Flask(__name__)
books = {1: {"id": 1, "title": "Python"}}


def find(book_id):
    return books.get(book_id) or abort(404)


def title_from_body():
    data = request.get_json(silent=True)
    title = data.get("title") if isinstance(data, dict) else None
    if not isinstance(title, str) or not title.strip():
        abort(400)
    return title.strip()


@app.get("/books")
def list_books():
    return list(books.values())


@app.get("/books/<int:book_id>")
def get_book(book_id):
    return find(book_id)


@app.post("/books")
def create_book():
    title = title_from_body()
    book_id = max(books, default=0) + 1
    books[book_id] = {"id": book_id, "title": title}
    return books[book_id], 201


@app.put("/books/<int:book_id>")
def replace_book(book_id):
    find(book_id)
    books[book_id] = {"id": book_id, "title": title_from_body()}
    return books[book_id]


@app.delete("/books/<int:book_id>")
def delete_book(book_id):
    find(book_id)
    del books[book_id]
    return "", 204


c = app.test_client()
print(c.post("/books", json={"title": "SQL"}).json)
print(c.put("/books/1", json={"title": "Python 3"}).json)
print(c.delete("/books/2").status_code, c.get("/books").json)

if "--serve" in sys.argv:
    app.run(debug=True)

# TRY IT: add PATCH.

"""Day 24: basic to advanced. Run: python levels.py"""
from flask import Flask, request, url_for
app = Flask(__name__)
books = {1: "Python"}

# Basic: GET all
@app.get("/books")
def all_books():
    return books | {}

# Intermediate: POST with validation
@app.post("/books")
def add():
    title = (request.get_json(silent=True) or {}).get("title")
    if not title:
        return {"error": "title required"}, 400
    new_id = max(books, default=0) + 1
    books[new_id] = title
    # Advanced: tell the client where the new item lives
    return {"id": new_id}, 201, {"Location": url_for("one", book_id=new_id)}

@app.get("/books/<int:book_id>")
def one(book_id):
    return {"title": books[book_id]} if book_id in books else ({"error": "missing"}, 404)

client = app.test_client()
response = client.post("/books", json={"title": "SQL"})
print(response.status_code, response.headers["Location"], client.get("/books").json)

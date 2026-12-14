"""LEVEL: Beginner. Resources, methods, status codes, JSON."""
import json
from http import HTTPStatus

book = {"id": 1, "title": "Python", "in_stock": True, "tags": ["code"], "isbn": None}
text = json.dumps(book, indent=2)
print(text)
print(json.loads(text)["tags"])

#   Method  URL        Meaning      Success
for row in [("GET", "/books", "list", 200), ("GET", "/books/1", "one", 200),
            ("POST", "/books", "create", 201), ("PUT", "/books/1", "replace", 200),
            ("PATCH", "/books/1", "change", 200), ("DELETE", "/books/1", "remove", 204)]:
    print(*row)

for code in (400, 401, 403, 404, 405, 409, 422, 429, 500):
    print(code, HTTPStatus(code).phrase)

# REST ideas: nouns as URLs, the method is the verb, each request carries all it needs.
# TRY IT: design the URLs for a hospital system.

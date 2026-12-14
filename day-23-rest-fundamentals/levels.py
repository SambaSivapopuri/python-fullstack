"""Day 23: basic to advanced. Run: python levels.py"""
import json

# Basic: Python <-> JSON
text = json.dumps({"id": 1, "active": True, "tag": None})
print(text, json.loads(text))

# Intermediate: method + URL = action
for method, url in [("GET", "/books"), ("POST", "/books"), ("DELETE", "/books/1")]:
    print(method, url)

# Advanced: paginate a collection with links
items = list(range(1, 8))
page, size = 2, 3
print(json.dumps({"data": items[(page - 1) * size: page * size], "total": len(items),
                  "next": f"/books?page={page + 1}"}, indent=2))

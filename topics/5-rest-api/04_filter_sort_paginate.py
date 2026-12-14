"""LEVEL: Intermediate. Query parameters for large collections."""
import sys

from flask import Flask, request

app = Flask(__name__)
PRODUCTS = [{"id": i, "name": f"Item {i}", "price": (i * 37) % 100,
             "type": "book" if i % 2 else "pen"} for i in range(1, 21)]


@app.get("/products")
def products():
    result = PRODUCTS
    kind = request.args.get("type")
    if kind:
        result = [p for p in result if p["type"] == kind]
    q = request.args.get("q", "").lower()
    result = [p for p in result if q in p["name"].lower()]

    sort = request.args.get("sort", "id")
    field = sort.lstrip("-")
    if field not in {"id", "price", "name"}:          # allow only known fields
        return {"error": "bad sort field"}, 400
    result = sorted(result, key=lambda p: p[field], reverse=sort.startswith("-"))

    page = max(request.args.get("page", 1, type=int), 1)
    size = min(max(request.args.get("size", 5, type=int), 1), 50)
    start = (page - 1) * size
    return {"data": result[start:start + size], "total": len(result), "page": page, "size": size}


print(app.test_client().get("/products?type=book&sort=-price&size=3").json)

if "--serve" in sys.argv:
    app.run(debug=True)

# TRY IT: add min_price and max_price filters.

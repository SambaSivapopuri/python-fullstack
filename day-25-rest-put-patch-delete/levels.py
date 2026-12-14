"""Day 25: basic to advanced. Run: python levels.py"""
from flask import Flask, request
from flask.views import MethodView
app = Flask(__name__)
items = {1: {"name": "Pen", "qty": 5}}

# Basic: DELETE
@app.delete("/items/<int:i>")
def remove(i):
    return ("", 204) if items.pop(i, None) else ({"error": "missing"}, 404)

# Intermediate: PATCH changes only what is sent
@app.patch("/items/<int:i>")
def patch(i):
    items[i].update(request.get_json())
    return items[i]

# Advanced: one class for several methods
class ItemAPI(MethodView):
    def get(self, i):
        return items.get(i) or ({"error": "missing"}, 404)
    def put(self, i):                      # replace everything
        items[i] = request.get_json()
        return items[i]

app.add_url_rule("/v2/items/<int:i>", view_func=ItemAPI.as_view("item"))
client = app.test_client()
print(client.patch("/items/1", json={"qty": 9}).json)
print(client.put("/v2/items/1", json={"name": "Ink"}).json)
print(client.delete("/items/1").status_code, client.delete("/items/1").status_code)

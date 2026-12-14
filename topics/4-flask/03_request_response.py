"""LEVEL: Intermediate. Reading requests and building responses."""
import sys

from flask import Flask, jsonify, make_response, request

app = Flask(__name__)


@app.get("/search")
def search():
    return {"q": request.args.get("q", ""), "page": request.args.get("page", 1, type=int)}


@app.post("/form")
def form():
    return {"name": request.form.get("name")}


@app.post("/upload")
def upload():
    file = request.files["file"]
    return {"name": file.filename, "bytes": len(file.read())}


@app.get("/headers")
def headers():
    response = make_response(jsonify(agent=request.headers.get("User-Agent")), 200)
    response.headers["X-Course"] = "Flask"
    return response


from io import BytesIO

client = app.test_client()
print(client.get("/search?q=sql&page=2").json)
print(client.post("/form", data={"name": "Asha"}).json)
print(client.post("/upload", data={"file": (BytesIO(b"hello"), "a.txt")}).json)
print(client.get("/headers").headers["X-Course"])

if "--serve" in sys.argv:
    app.run(debug=True)

# For real uploads: limit MAX_CONTENT_LENGTH and clean names with secure_filename.
# TRY IT: return status 400 when "name" is missing from the form.

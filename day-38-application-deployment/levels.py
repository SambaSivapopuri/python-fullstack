"""Day 38: basic to advanced. Run: python levels.py"""
import logging
from flask import Flask
app = Flask(__name__)

# Basic: health check
@app.get("/health")
def health():
    return {"status": "ok"}

# Intermediate: security headers on every response
@app.after_request
def secure(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    return response

# Advanced: log errors, but show users a safe message
@app.errorhandler(500)
def broken(error):
    logging.error("Server error: %s", error.original_exception)
    return {"error": "Something went wrong"}, 500

@app.get("/boom")
def boom():
    1 / 0

client = app.test_client()
print(client.get("/health").json, client.get("/boom").json)

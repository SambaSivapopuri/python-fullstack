"""Day 18: basic to advanced. Run: python levels.py"""
from urllib.parse import parse_qs, urlparse
from http import HTTPStatus

# Basic: parts of a URL
url = urlparse("http://localhost:5000/students?city=Pune&page=2")
print(url.scheme, url.netloc, url.path, url.query)

# Intermediate: query values and status codes
print(parse_qs(url.query))
for code in (200, 201, 404, 500):
    print(code, HTTPStatus(code).phrase)

# Advanced: what a raw HTTP request looks like
request = "GET /students HTTP/1.1\r\nHost: localhost\r\nAccept: application/json\r\n\r\n"
line, *headers = request.strip().split("\r\n")
print(line.split(), dict(h.split(": ", 1) for h in headers))

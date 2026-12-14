"""Day 18 practice. Write the code, then run: python practice.py
Every line should say PASS."""
from urllib.parse import parse_qs, urlparse

def path_of(url):
    """Basic: return the path part of a URL."""
    raise NotImplementedError("write your code here")

def status_family(code):
    """Intermediate: 'success' for 2xx, 'redirect' 3xx, 'client error' 4xx, 'server error' 5xx."""
    raise NotImplementedError("write your code here")

def parse_request_line(line):
    """Advanced: 'GET /a?x=1 HTTP/1.1' -> ('GET', '/a', {'x': '1'})"""
    raise NotImplementedError("write your code here")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("path_of", lambda: path_of("http://x.com/a/b?c=1") == "/a/b")
check("status_family", lambda: [status_family(c) for c in (200, 302, 404, 503)] == ["success", "redirect", "client error", "server error"])
check("parse_request_line", lambda: parse_request_line("GET /a?x=1 HTTP/1.1") == ("GET", "/a", {"x": "1"}))

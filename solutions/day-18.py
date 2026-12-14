"""Day 18 answers."""
from urllib.parse import parse_qs, urlparse

def path_of(url):
    """Basic: return the path part of a URL."""
    return urlparse(url).path

def status_family(code):
    """Intermediate: 'success' for 2xx, 'redirect' 3xx, 'client error' 4xx, 'server error' 5xx."""
    return {2: "success", 3: "redirect", 4: "client error", 5: "server error"}[code // 100]

def parse_request_line(line):
    """Advanced: 'GET /a?x=1 HTTP/1.1' -> ('GET', '/a', {'x': '1'})"""
    method, target, _ = line.split()
    parts = urlparse(target)
    return method, parts.path, {k: v[0] for k, v in parse_qs(parts.query).items()}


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

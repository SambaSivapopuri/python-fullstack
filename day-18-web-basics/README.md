# Day 18: HTTP, Client-Server and Web Application Flow

## Explanation
- **Client:** asks (your browser).
- **Server:** answers (a program waiting for requests).
- **HTTP:** the rules they use to talk. **HTTPS** is the encrypted form.

### A URL
```
http://localhost:5000/students?city=Chennai
 scheme  host    port   path     query string
```

### Request and response
A request has a **method**, path, headers and sometimes a body.
A response has a **status code**, headers and a body.

| Code | Meaning |
|---|---|
| 200 | OK |
| 404 | Not found |
| 500 | Server error |

## Run
```
python server.py
```
Open http://localhost:8000, then press F12 and look at the **Network** tab. Stop with Ctrl+C.

## Practice
1. What status code do you get for `/abc`?
2. List the headers your browser sends.

## Basic to advanced
1. **Learn:** run `python levels.py` and read [levels.py](levels.py).
2. **Practice:** complete [practice.py](practice.py), then run `python practice.py`.

| Level | Function | Task |
|---|---|---|
| Basic | `path_of` | return the path part of a URL. |
| Intermediate | `status_family` | 'success' for 2xx, 'redirect' 3xx, 'client error' 4xx, 'server error' 5xx. |
| Advanced | `parse_request_line` | 'GET /a?x=1 HTTP/1.1' -> ('GET', '/a', {'x': '1'}) |

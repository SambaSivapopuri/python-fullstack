"""LEVEL: Advanced. Error pages, request hooks, the g object, logging."""
import logging
import sys
import time

from flask import Flask, abort, g, request

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")
app = Flask(__name__)


@app.before_request
def start_timer():
    g.start = time.perf_counter()         # g lives for one request


@app.after_request
def log_request(response):
    app.logger.info("%s %s %s %.4fs", request.method, request.path,
                    response.status_code, time.perf_counter() - g.start)
    return response


@app.errorhandler(404)
def not_found(error):
    return "That page does not exist", 404


@app.errorhandler(500)
def server_error(error):
    return "Something went wrong", 500    # never show details to users


@app.get("/private")
def private():
    abort(403)


@app.get("/crash")
def crash():
    raise RuntimeError("demo failure")


client = app.test_client()
for url in ("/private", "/nothing", "/crash"):
    print(url, client.get(url).status_code)

if "--serve" in sys.argv:
    app.run()

# TRY IT: add a custom page for 403.

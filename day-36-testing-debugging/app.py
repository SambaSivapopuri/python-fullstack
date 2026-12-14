from flask import Flask, request

app = Flask(__name__)


def discount(price, percent):
    if price < 0 or not 0 <= percent <= 100:
        raise ValueError("invalid price or percent")
    return round(price - price * percent / 100, 2)


@app.get("/discount")
def discount_route():
    try:
        price = float(request.args["price"])
        percent = float(request.args["percent"])
        return {"final": discount(price, percent)}
    except (KeyError, ValueError):
        return {"error": "give a valid price and percent"}, 400

"""LEVEL: Intermediate. Modules, exceptions, files, JSON, CSV."""
import csv
import json
import random
import tempfile
from contextlib import contextmanager
from datetime import datetime, timedelta
from pathlib import Path

random.seed(1)
print(random.randint(1, 6), random.choice("abc"))
print((datetime(2026, 1, 1) + timedelta(days=30)).strftime("%d-%m-%Y"))


class TooYoung(Exception):
    def __init__(self, age):
        super().__init__(f"age {age} is below 18")
        self.age = age


for value in ["20", "x", "10"]:
    try:
        age = int(value)
        if age < 18:
            raise TooYoung(age)
    except ValueError:
        print("not a number:", value)
    except TooYoung as error:
        print(error)
    else:
        print("ok:", age)
    finally:
        print("checked", value)

folder = Path(tempfile.mkdtemp())
path = folder / "data.txt"
path.write_text("a\nb\n", encoding="utf-8")
with path.open(encoding="utf-8") as file:
    print([line.strip() for line in file])

(folder / "s.json").write_text(json.dumps({"ids": [1, 2]}), encoding="utf-8")
print(json.loads((folder / "s.json").read_text(encoding="utf-8")))

with open(folder / "s.csv", "w", newline="", encoding="utf-8") as file:
    csv.writer(file).writerows([["name", "marks"], ["Asha", 90]])
with open(folder / "s.csv", newline="", encoding="utf-8") as file:
    print(list(csv.DictReader(file)))


@contextmanager
def section(title):                        # your own "with" block
    print("start", title)
    try:
        yield
    finally:
        print("end", title)


with section("report"):
    print("working")

# TRY IT: save a to-do list to JSON and load it again.

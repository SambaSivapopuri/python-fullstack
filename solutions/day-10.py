"""Day 10 answers."""
import csv
import json
import tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())

def count_lines(path):
    """Basic: number of lines in a text file."""
    return len(Path(path).read_text(encoding="utf-8").splitlines())

def save_and_load(path, data):
    """Intermediate: write data as JSON to path, read it back and return it."""
    Path(path).write_text(json.dumps(data), encoding="utf-8")
    return json.loads(Path(path).read_text(encoding="utf-8"))

def topper(csv_path):
    """Advanced: CSV has columns name,marks. Return the name with the highest marks."""
    with open(csv_path, newline="", encoding="utf-8") as f:
        return max(csv.DictReader(f), key=lambda r: int(r["marks"]))["name"]

(folder / "n.txt").write_text("a\nb\nc\n", encoding="utf-8")
(folder / "m.csv").write_text("name,marks\nAsha,9\nRavi,100\n", encoding="utf-8")


def check(name, test):
    try:
        print("PASS" if test() else "FAIL", name)
    except NotImplementedError:
        print("TODO", name)
    except Exception as error:
        print("FAIL", name, "->", type(error).__name__, error)


check("count_lines", lambda: count_lines(folder / "n.txt") == 3)
check("save_and_load", lambda: save_and_load(folder / "d.json", {"a": [1]}) == {"a": [1]})
check("topper", lambda: topper(folder / "m.csv") == "Ravi")

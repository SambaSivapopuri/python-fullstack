"""Day 10: basic to advanced. Run: python levels.py"""
import csv, json, tempfile
from pathlib import Path

folder = Path(tempfile.mkdtemp())

# Basic: write and read text
(folder / "a.txt").write_text("one\ntwo\n", encoding="utf-8")
print((folder / "a.txt").read_text(encoding="utf-8").splitlines())

# Intermediate: CSV and JSON
with open(folder / "a.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["name", "marks"])
    writer.writeheader()
    writer.writerow({"name": "Asha", "marks": 80})
print(json.dumps({"ok": True}))

# Advanced: read a large file line by line with a generator
with open(folder / "a.txt", encoding="utf-8") as f:
    print(sum(len(line.strip()) for line in f), "characters")

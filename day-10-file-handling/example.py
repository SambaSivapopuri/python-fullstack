import csv
import json
from pathlib import Path

folder = Path(__file__).parent / "output"
folder.mkdir(exist_ok=True)

notes = folder / "notes.txt"
notes.write_text("Day 10\n", encoding="utf-8")
with notes.open("a", encoding="utf-8") as file:
    file.write("Files keep data.\n")
print(notes.read_text(encoding="utf-8"))

with open(folder / "marks.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "marks"])
    writer.writerows([["Asha", 88], ["Ravi", 76]])

with open(folder / "marks.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        print(row["name"], row["marks"])

student = {"name": "Asha", "skills": ["Python", "SQL"]}
(folder / "student.json").write_text(json.dumps(student, indent=2), encoding="utf-8")
print(json.loads((folder / "student.json").read_text(encoding="utf-8")))

print("Files:", sorted(p.name for p in folder.iterdir()))

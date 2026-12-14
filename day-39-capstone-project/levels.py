"""Day 39: basic to advanced. Run: python levels.py"""
# Plan a project feature in three steps: data, rule, API.
from dataclasses import asdict, dataclass
from datetime import date

# Basic: the data
@dataclass
class Task:
    title: str
    due: date
    priority: int = 2
    done: bool = False

tasks = [Task("Report", date(2027, 1, 10), 1), Task("Read", date(2027, 1, 5))]

# Intermediate: the rule
ordered = sorted(tasks, key=lambda t: (t.done, t.priority, t.due))

# Advanced: what the API would send
print([asdict(t) | {"due": t.due.isoformat()} for t in ordered])

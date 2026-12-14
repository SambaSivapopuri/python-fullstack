"""LEVEL: Intermediate. Sets and dictionaries."""
from collections import Counter, defaultdict, deque

a, b = {1, 2, 3}, {3, 4}
print(a | b, a & b, a - b, a ^ b, a <= b)

student = {"name": "Asha", "marks": 88}
student["city"] = "Pune"
student.update(marks=92)
print(student.get("age", "NA"), "city" in student)
for key, value in student.items():
    print(key, value)
print(student.pop("city"), list(student.keys()), list(student.values()))

print({n: n ** 2 for n in range(4)})
print({"a": 1} | {"b": 2})           # merge

# Advanced containers
print(Counter("banana").most_common())
groups = defaultdict(list)
for word in ["ant", "bee", "ape"]:
    groups[word[0]].append(word)
print(dict(groups))
queue = deque([1, 2, 3])
queue.appendleft(0)
print(queue.popleft(), queue.pop(), queue)

# TRY IT: find the most common word in a paragraph.

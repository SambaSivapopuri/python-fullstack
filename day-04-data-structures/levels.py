"""Day 4: basic to advanced. Run: python levels.py"""
# Basic: list and dict
fruits = ["apple", "mango"]
fruits.append("kiwi")
ages = {"Asha": 20}
print(fruits, ages["Asha"])

# Intermediate: slicing, sets, safe lookup
print(fruits[::-1], set("banana"), ages.get("Ravi", "unknown"))

# Advanced: nested data, unpacking, Counter
from collections import Counter, defaultdict
first, *rest = fruits
print(first, rest)
print(Counter("mississippi").most_common(2))
by_city = defaultdict(list)
for name, city in [("Asha", "Pune"), ("Ravi", "Pune")]:
    by_city[city].append(name)
print(dict(by_city))

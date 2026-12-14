from functools import reduce

marks = [35, 72, 90, 28]

print(list(map(lambda m: m + 5, marks)))
print(list(filter(lambda m: m >= 40, marks)))
print(reduce(lambda total, m: total + m, marks, 0))

students = [{"name": "Asha", "marks": 72}, {"name": "Ravi", "marks": 90}]
print(sorted(students, key=lambda s: s["marks"], reverse=True))
print("Original unchanged:", marks)

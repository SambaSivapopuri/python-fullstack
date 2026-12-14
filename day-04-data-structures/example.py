word = "full stack"
print(word.upper(), word.split(), word[::-1])

marks = [72, 88, 65]
marks.append(91)
marks.sort(reverse=True)
print("Marks:", marks)

point = (10, 20)
x, y = point
print("x =", x, "y =", y)

java = {"Asha", "Ravi"}
python = {"Ravi", "John"}
print("Both:", java & python, "All:", java | python)

student = {"name": "Asha", "age": 20}
student["course"] = "Full Stack"
for key, value in student.items():
    print(key, "=", value)

for marks in [95, 80, 45]:
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    else:
        grade = "C"
    print(marks, "->", grade)

rows = 5

print("\nRight triangle")
for i in range(1, rows + 1):
    print("*" * i)

print("\nPyramid")
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))

print("\nCountdown")
n = 3
while n > 0:
    print(n)
    n -= 1

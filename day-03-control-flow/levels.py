"""Day 3: basic to advanced. Run: python levels.py"""
# Basic: if and for
for n in range(1, 4):
    print(n, "odd" if n % 2 else "even")

# Intermediate: nested loops
for row in range(1, 4):
    print(" ".join(str(col) for col in range(1, row + 1)))

# Advanced: match statement and loop-else
command = "stop"
match command:
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown")

for d in range(2, 7):
    if 7 % d == 0:
        break
else:
    print("7 is prime")

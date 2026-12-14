name = input("Your name: ")
m1 = float(input("Marks in subject 1: "))
m2 = float(input("Marks in subject 2: "))

total = m1 + m2
average = total / 2

print(f"Student : {name}")
print(f"Total   : {total}")
print(f"Average : {average:.2f}")
print(f"Passed  : {average >= 40}")

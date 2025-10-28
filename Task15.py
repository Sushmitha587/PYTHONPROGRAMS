# Write a Python script that reads a list
# of marks and prints “Pass” if all marks are above 40, otherwise “Fail”, using
# logical AND.


marks = []  # empty list to store marks

n = int(input("Enter how many subjects: "))

for i in range(n):
    m = int(input(f"Enter mark of subject {i+1}: "))
    marks.append(m)

# Check using logical AND
all_pass = True
for mark in marks:
    if not (mark > 40):   # if any mark is NOT greater than 40
        all_pass = False
        break

if all_pass:
    print("Pass")
else:
    print("Fail")

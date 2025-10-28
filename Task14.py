# Using logical operators, write a
# program that accepts a user’s age and salary and determines if they are
# eligible for a loan (age ≥ 21 and salary ≥ ₹25,000).

age=int(input("enter the age"))
salary = int(input("enter the salary"))

if age >=21 and salary >= 25000:
    print("eligible to take loan")
else:
    print("not eligible")
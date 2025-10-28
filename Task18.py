# Using nested if-else, write a program
# that classifies a triangle as equilateral, isosceles, or scalene based on user
# input sides.

# Program to classify a triangle based on its sides

a = float(input("Enter side 1: "))
b = float(input("Enter side 2: "))
c = float(input("Enter side 3: "))

# Check if it is a valid triangle first
if (a + b > c) and (b + c > a) and (a + c > b):
    
    # Nested if-else for classification
    if a == b and b == c:
        print("Equilateral Triangle")
    else:
        if a == b or b == c or a == c:
            print("Isosceles Triangle")
        else:
            print("Scalene Triangle")
else:
    print("Not a valid triangle")

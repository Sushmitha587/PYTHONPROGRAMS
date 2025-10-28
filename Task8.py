# Write a program to find the greatest
# common divisor (GCD) of two numbers without using the math library, using a
# while loop.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

while b != 0:
    a, b = b, a % b

print("GCD is", a)

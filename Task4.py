# Create a program that accepts a number
# and prints all factors of that number using a for loop.

number = int(input("enter the Number"))

for i in range(1 ,  number+1):
    if number%i == 0:
        print(i)

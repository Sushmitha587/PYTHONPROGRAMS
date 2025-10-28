# Write a while loop program that keeps
# asking the user to enter a positive number and stops only when the user enters
# a negative number.

while True: # is an infinite loop it will run util  it get Break
    number = int(input("enter the number"))
    if number <0:
        print("is a negative number")
        break 
    print(number)

# Write a Python program that checks if a
# number is divisible by both 3 and 5, but not by 7.

num = int(input("enter the number"))

if num % 3==0 and num % 5 == 0 and num % 7 != 0:
    print("number is divisible by 3,5 but not 7")
else:
    print("don't statisfies a condition")
    


    
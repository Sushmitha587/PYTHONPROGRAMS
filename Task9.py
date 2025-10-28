# Develop a program that checks whether an
# input number is a palindrome using loops and conditional statements.

num = int(input("enter the number"))
Original_num = num
rev=0

while num!=0:
    digit = num%10
    rev=rev * 10 + digit
    num=num//10
   

    
if(Original_num==rev):
    print("is a palindrome  number")
else:
    print('not a palindrome number')
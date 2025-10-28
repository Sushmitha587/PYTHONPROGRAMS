# Write a Python program to print all
# prime numbers between 10 and 100 using a for loop and if conditions.


            
for num in range(10,101):
    if num > 1:
        for i in range(2,num):
            if num%i==0:
                break
        else:
            print(num)

# Using a for loop, generate a list of
# squares of only the odd numbers from 1 to 20.

squares = []
for num in range(1,21):
    if (num%2)!=0 :
        numbers = num*num
        squares.append(numbers)
print(squares)
        
    
        

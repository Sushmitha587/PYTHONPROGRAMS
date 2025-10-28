# Write a script that opens a file named
# data.txt, reads its numbers, and prints the sum of only even numbers found in
# the file.



with open("sum.txt", "r") as file:
    even_sum = 0
    
    for line in file:        # read file line by line
        numbers = line.split()   # split numbers in that line
        
        for num in numbers:
            num = int(num)       # convert string to integer
            if num % 2 == 0:     # check even number
                even_sum += num  # add to sum

print("Sum of even numbers =", even_sum)

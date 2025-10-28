# Write a Python script to count how many
# vowels are present in a given string without using built-in count functions.

count = 0
vowels = "aeiouAEIOU"

name = input("enter the name")
for char in name: # char will check each of character in name
    if char in vowels: # char check if the char is present in the vowels if it is presented ther count will be incremented
        count +=1
print(count)
    









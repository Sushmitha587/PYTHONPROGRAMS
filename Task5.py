# Write a Python program that reads 5
# names from the user and stores only the names that start with a vowel into a
# new list.
list =[]
vowels = "aeiouAEIOU"

for i in range(5):
    name=input("enter the names")
    if name[0] in vowels:
        list.append(name)
print(list)
    
    

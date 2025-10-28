# Write a Python script that reads a text
# file line by line and prints only the lines containing the word “Python”
# (case-insensitive).

file = open("sample.txt ",'r')
for i in file: # read line by line in file
    if "python" in i.lower():   
        print(i.strip())



 
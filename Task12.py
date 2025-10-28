# Write a script to copy the contents of
# one text file into another, but exclude all lines that start with a “#” symbol.


src = open("sample.txt", "r") #source file in read mode


dest = open("destination.txt", "w") # open target file in write mode

for line in src:
    if not line.strip().startswith("#"):  # check if the line starts with '#'
        dest.write(line)   # copy only if not starting with '#'


src.close()
dest.close()

print("File copied successfully (excluding # lines).")

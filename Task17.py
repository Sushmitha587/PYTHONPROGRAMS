# Write a Python program that asks for a
# password and grants access only if the password matches and the user has not
# exceeded 3 failed attempts (use while loop and logical operators).

# Program to check password with max 3 attempts

correct_password = "admin123"
attempts = 0

while attempts < 3:   # allow maximum 3 attempts
    password = input("Enter password: ")

    if password == correct_password:   # check correct password
        print("Access Granted ")
        break
    else:
        attempts += 1
        print("Wrong password! Attempts left:", 3 - attempts)

# If user used all 3 attempts
if attempts == 3:
    print("Access Denied  ")

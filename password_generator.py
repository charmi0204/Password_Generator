
import random
import string

print("===== PASSWORD GENERATOR =====")

# Step 1: Password Length
length = int(input("Enter password length: "))

# Step 2: Letters, Numbers and Symbols
letters = string.ascii_letters
numbers = string.digits
symbols = string.punctuation

all_characters = letters + numbers + symbols

# Step 5: Multiple Passwords
count = int(input("How many passwords do you want? "))

# Step 3 and 4: Generate and Display Password
for i in range(count):

    password = ""

    for j in range(length):
        password += random.choice(all_characters)

    print("Password", i + 1, ":", password)

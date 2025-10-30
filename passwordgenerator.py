import random
import string

print("=== PASSWORD GENERATOR ===")

# Step 1: Ask user for password length
length = int(input("Enter the desired password length: "))

# Step 2: Define possible characters
letters = string.ascii_letters       # a-z, A-Z
digits = string.digits               # 0-9
symbols = string.punctuation         # special characters like @#$%!

# Combine all characters
all_characters = letters + digits + symbols

# Step 3: Generate random password
password = ''.join(random.choice(all_characters) for _ in range(length))

# Step 4: Display the password
print("\nGenerated Password:", password)
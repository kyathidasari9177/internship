import re  # regex module

# Ask user for a password
password = input("Enter your password: ")

# Check conditions
if len(password) < 8:
    print("Weak: Password must be at least 8 characters long.")
elif not re.search(r"[A-Z]", password):
    print("Weak: Password must contain at least one uppercase letter.")
elif not re.search(r"[a-z]", password):
    print("Weak: Password must contain at least one lowercase letter.")
elif not re.search(r"[0-9]", password):
    print("Weak: Password must contain at least one number.")
elif not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    print("Weak: Password must contain at least one special character.")
else:
    print("Strong Password ✅")

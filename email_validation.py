
import re

# Regular expression pattern
pattern = r'^[a-zA-Z0-9._-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

# First email
test = "sarika123@gmail.com"

# Check email
match = re.match(pattern, test)

print("Input:", test)
print("Valid Email" if match else "Invalid Email")

# Second email
test = "sarika123gmail.com"

match = re.match(pattern, test)

print("Input:", test)
print("Valid Email" if match else "Invalid Email")

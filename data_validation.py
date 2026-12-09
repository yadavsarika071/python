
import re

# Task 1: Validate Age
age = input("Enter your age: ")

if re.fullmatch(r'\d{1,3}', age) and 1 <= int(age) <= 120:
    print("Valid Age")
else:
    print("Invalid Age")


# Validate Phone Number
phone = input("Enter your phone number: ")

if re.fullmatch(r'[6-9]\d{9}', phone):
    print("Valid Phone Number")
else:
    print("Invalid Phone Number")


# Validate Email
email = input("Enter your email: ")

pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

if re.fullmatch(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")


# Task 2: Text Cleaning
text = input("Enter text: ")

# Remove special characters
cleaned_text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

# Remove extra spaces
cleaned_text = re.sub(r'\s+', ' ', cleaned_text).strip()

print("Original Text:", text)
print("Cleaned Text:", cleaned_text)

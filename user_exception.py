
# User Defined Exception

# Create custom exception
class InvalidAgeError(Exception):
    pass


# Function to check age
def check_age(age):

    if age < 18:
        raise InvalidAgeError("Age must be 18 or above")

    else:
        print("Eligible for voting")


# Take input from user
try:
    age = int(input("Enter your age: "))

    check_age(age)

except InvalidAgeError as e:
    print("Custom Exception:", e)

except ValueError:
    print("Please enter a valid number")

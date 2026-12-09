
# Task 1: Lambda function to check even number

is_even = lambda n: n % 2 == 0


# Task 2: Recursive function to sum even numbers

def sum_even(n):

    if n <= 0:
        return 0

    if is_even(n):
        return n + sum_even(n - 1)

    else:
        return sum_even(n - 1)


# Task 3: Print the sum

num = int(input("Enter a number: "))

result = sum_even(num)

print("Sum of even numbers:", result)

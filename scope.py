#. Local Scope
def my_function():
    x = 10
    print(x)

my_function()

# Global Scope
x = 100

def my_function():
    print(x)

my_function()
print(x)



count=0
def add():
    global count
    count += 1
    add()
    print(count) 
#Using the global keyword 

count = 0

def add():
    global count
    count += 1

add()
add()
add()

print(count)


# Nested Function Scope
def outer():
    print("This is outer function")

    def inner():
        print("This is inner function")

    inner()

outer()

#nonlocal keyword

def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        print("Inner:", count)

    inner()
    inner()

    print("Outer:", count)

outer()
#LEGB in Action (All Together)

x = "Global"

def outer():

    x = "Enclosing"

    def inner():

        x = "Local"
        print(x)

    inner()

outer()

print(x)

# practicing   time

# write easy

a = 5

def f():
    a = 10
    print(a)

f()
print(a)


# Medium
total = 0

def add(n):
    global total
    total = total + n

add(5)
print(total)

#Hard
def outer():
    n = 1

    def inner():
        nonlocal n
        n = n * 3

    inner()
    inner()

    return n

print(outer())
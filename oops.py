class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def describe(self):
        print(self.color, self.brand)


# Creating objects
car1 = Car("Toyota", "Red")
car2 = Car("Honda", "Blue")

# Calling methods
car1.describe()
car2.describe()

# Accessing object attribute
print(car1.brand)

#create  object   tarzan of  human  class  and display it's  information  using  display_info() function 

class Human:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender

    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Gender:", self.gender)


# Creating object
tarzan = Human("Tarzan", 25, "Male")

# Displaying information
tarzan.display_info()

# Deleting gender attribute
del tarzan.gender

# Displaying remaining information
print("Name:", tarzan.name)
print("Age:", tarzan.age)


# attribute  exit  karta  hai  ye  nhi
hasattr(tarzan, 'gender')  

#Let's  create  a  Car  class  with  properties  - model , brand   , fuel_type  and   price . And  also  add two method s :one  to display  the  car 's  detail and  another  to calculate  the  rpice  after  applying  a  discount

class Car:
    def __init__(self, model, brand, fuel_type, price):
        self.model = model
        self.brand = brand
        self.fuel_type = fuel_type
        self.price = price

    # Method 1: Display car details
    def display_details(self):
        print("Model:", self.model)
        print("Brand:", self.brand)
        print("Fuel Type:", self.fuel_type)
        print("Price:", self.price)

    # Method 2: Calculate discounted price
    def calculate_discount(self, discount):
        final_price = self.price - (self.price * discount / 100)
        print("Price after discount:", final_price)


# Creating object
car1 = Car("Fortuner", "Toyota", "Diesel", 719999)

# Calling methods
car1.display_details()

car1.calculate_discount(10)


# Inheritance  in  human

# Single  Inheritance in  code
# Parent class
class Animal:
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(self.name, "is eating")

    def make_sound(self):
        print("Animal sound")


# Child class
class Dog(Animal):
    def bark(self):
        print(self.name, "is barking")


# Creating object
dog1 = Dog("Tommy")

dog1.eat()
dog1.make_sound()
dog1.bark()


 #  Multiple  Inheritance
class Flyer:
   def fly(self):
       print("Flying in the sky")
class Swimmer:
    def swim(self):
        print("Swimming in the water")
class Duck(Flyer, Swimmer):

    pass
d=Duck()
d.fly()
d.swim()


#Multilevel Inheritance
class  Animal:

    def speak(self):
        print("Animal speaks")
class  Mannal(Animal):
    def walk(self):
        print("Mammal walks")
class  Dog(Mannal):
    def bark(self):
        print("Dog barks")


dog = Dog()
dog.speak()
dog.walk()
dog.bark()


#  5. Hybrid Inheritance

# Parent class
class Animal:
    def eat(self):
        print("Animal is eating")


# Child class 1
class Dog(Animal):
    def bark(self):
        print("Dog is barking")


# Child class 2
class Cat(Animal):
    def meow(self):
        print("Cat is meowing")


# Multiple inheritance
class Puppy(Dog, Cat):
    def play(self):
        print("Puppy is playing")


# Creating object
p = Puppy()

p.eat()
p.bark()
p.meow()
p.play()
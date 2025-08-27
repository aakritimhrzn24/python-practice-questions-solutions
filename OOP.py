# 49. Create a class Car with attributes and methods to start and stop.
class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        self.is_running = False

    def start(self):
        self.is_running = True
        print(f"{self.brand} {self.model} started.")

    def stop(self):
        self.is_running = False
        print(f"{self.brand} {self.model} stopped.")

car1 = Car("Toyota", "Corolla")
car1.start()
car1.stop()
print()

# 50. BankAccount class with deposit and withdraw.
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient balance.")

account = BankAccount("Alice", 1000)
account.deposit(500)
account.withdraw(300)
account.withdraw(1500)
print()

# 51. Inheritance: Animal → Dog, Cat
class Animal:
    def speak(self):
        print("Animal makes a sound.")

class Dog(Animal):
    def speak(self):
        print("Woof!")

class Cat(Animal):
    def speak(self):
        print("Meow!")

Dog().speak()
Cat().speak()
print()

# 52. Method overriding demonstration
class Vehicle:
    def start(self):
        print("Vehicle starting...")

class Bike(Vehicle):
    def start(self):
        print("Bike starting with kick or self-start.")

Bike().start()
print()

# 53. @staticmethod and @classmethod
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

    @classmethod
    def info(cls):
        print(f"This is {cls.__name__} class.")

print(MathUtils.add(5, 3))
MathUtils.info()
print()

# 54. Student class with grade calculation
class Student:
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"

student1 = Student("John", 20, 85)
print(student1.name, "Grade:", student1.calculate_grade())
print()

# 55. Library class to manage books
class Library:
    def __init__(self):
        self.books = []

    def add_book(self, title):
        self.books.append(title)
        print(f"Added book: {title}")

    def remove_book(self, title):
        if title in self.books:
            self.books.remove(title)
            print(f"Removed book: {title}")
        else:
            print("Book not found.")

    def list_books(self):
        print("Books in library:", self.books)

lib = Library()
lib.add_book("Python Programming")
lib.add_book("Data Structures")
lib.list_books()
lib.remove_book("Python Programming")
lib.list_books()
print()

# 56. Overload + operator for a custom class
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)

    def __repr__(self):
        return f"Point({self.x}, {self.y})"

p1 = Point(2, 3)
p2 = Point(4, 5)
print(p1 + p2)
print()

# 57. Private and protected variables
class Example:
    def __init__(self):
        self._protected = "Protected variable"
        self.__private = "Private variable"

    def get_private(self):
        return self.__private

obj = Example()
print(obj._protected)        # Accessible but discouraged
print(obj.get_private())     # Access private via method
print()

# 58. Class that tracks number of objects
class Counter:
    count = 0

    def __init__(self):
        Counter.count += 1

    @classmethod
    def get_count(cls):
        return cls.count

c1 = Counter()
c2 = Counter()
c3 = Counter()
print("Objects created:", Counter.get_count())
